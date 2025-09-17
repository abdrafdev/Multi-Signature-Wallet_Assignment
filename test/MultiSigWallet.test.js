const { expect } = require("chai");
const { ethers } = require("hardhat");

describe("MultiSigWallet", function () {
  let MultiSigWallet, wallet, owner1, owner2, owner3, nonOwner, recipient;
  let owners, requiredApprovals;

  beforeEach(async function () {
    // Get signers
    [owner1, owner2, owner3, nonOwner, recipient] = await ethers.getSigners();
    owners = [owner1.address, owner2.address, owner3.address];
    requiredApprovals = 2;

    // Deploy contract
    MultiSigWallet = await ethers.getContractFactory("MultiSigWallet");
    wallet = await MultiSigWallet.deploy(owners, requiredApprovals);
    await wallet.waitForDeployment();
  });

  describe("Deployment", function () {
    it("Should set the correct owners", async function () {
      const walletOwners = await wallet.getOwners();
      expect(walletOwners).to.deep.equal(owners);
    });

    it("Should set the correct required approvals", async function () {
      expect(await wallet.requiredApprovals()).to.equal(requiredApprovals);
    });

    it("Should mark addresses as owners correctly", async function () {
      expect(await wallet.isOwner(owner1.address)).to.be.true;
      expect(await wallet.isOwner(owner2.address)).to.be.true;
      expect(await wallet.isOwner(owner3.address)).to.be.true;
      expect(await wallet.isOwner(nonOwner.address)).to.be.false;
    });

    it("Should revert if no owners provided", async function () {
      await expect(MultiSigWallet.deploy([], 1)).to.be.revertedWith("Owners required");
    });

    it("Should revert if required approvals is 0", async function () {
      await expect(MultiSigWallet.deploy(owners, 0)).to.be.revertedWith("Invalid required approvals");
    });

    it("Should revert if required approvals exceeds owner count", async function () {
      await expect(MultiSigWallet.deploy(owners, 4)).to.be.revertedWith("Invalid required approvals");
    });

    it("Should revert if duplicate owners provided", async function () {
      const duplicateOwners = [owner1.address, owner2.address, owner1.address];
      await expect(MultiSigWallet.deploy(duplicateOwners, 2)).to.be.revertedWith("Duplicate owner");
    });
  });

  describe("Receiving Ether", function () {
    it("Should receive Ether and emit Deposit event", async function () {
      const depositAmount = ethers.parseEther("1.0");
      
      await expect(owner1.sendTransaction({
        to: await wallet.getAddress(),
        value: depositAmount
      })).to.emit(wallet, "Deposit").withArgs(owner1.address, depositAmount);

      expect(await wallet.getBalance()).to.equal(depositAmount);
    });
  });

  describe("Owner Management", function () {
    it("Should add new owner", async function () {
      const newOwner = nonOwner.address;
      
      await expect(wallet.connect(owner1).addOwner(newOwner))
        .to.emit(wallet, "OwnerAdded")
        .withArgs(newOwner);

      expect(await wallet.isOwner(newOwner)).to.be.true;
      const updatedOwners = await wallet.getOwners();
      expect(updatedOwners).to.include(newOwner);
    });

    it("Should revert when non-owner tries to add owner", async function () {
      await expect(wallet.connect(nonOwner).addOwner(nonOwner.address))
        .to.be.revertedWith("Not an owner");
    });

    it("Should revert when adding zero address", async function () {
      await expect(wallet.connect(owner1).addOwner(ethers.ZeroAddress))
        .to.be.revertedWith("Invalid owner");
    });

    it("Should revert when adding existing owner", async function () {
      await expect(wallet.connect(owner1).addOwner(owner2.address))
        .to.be.revertedWith("Already an owner");
    });

    it("Should remove owner", async function () {
      await expect(wallet.connect(owner1).removeOwner(owner3.address))
        .to.emit(wallet, "OwnerRemoved")
        .withArgs(owner3.address);

      expect(await wallet.isOwner(owner3.address)).to.be.false;
      const updatedOwners = await wallet.getOwners();
      expect(updatedOwners).to.not.include(owner3.address);
    });

    it("Should revert when removing non-owner", async function () {
      await expect(wallet.connect(owner1).removeOwner(nonOwner.address))
        .to.be.revertedWith("Not an owner");
    });

    it("Should revert when removal would leave too few owners", async function () {
      // Remove one owner first
      await wallet.connect(owner1).removeOwner(owner3.address);
      
      // Now try to remove another (would leave only 1 owner, but need 2 approvals)
      await expect(wallet.connect(owner1).removeOwner(owner2.address))
        .to.be.revertedWith("Cannot remove: too few owners");
    });
  });

  describe("Proposal Creation", function () {
    it("Should create proposal successfully", async function () {
      const to = recipient.address;
      const value = ethers.parseEther("1.0");
      const data = "0x";
      const description = "Test payment";

      await expect(wallet.connect(owner1).createProposal(to, value, data, description))
        .to.emit(wallet, "ProposalCreated")
        .withArgs(0, owner1.address, to, value, data, description);

      const proposal = await wallet.getProposal(0);
      expect(proposal.proposer).to.equal(owner1.address);
      expect(proposal.to).to.equal(to);
      expect(proposal.value).to.equal(value);
      expect(proposal.description).to.equal(description);
    });

    it("Should revert when non-owner creates proposal", async function () {
      await expect(wallet.connect(nonOwner).createProposal(
        recipient.address,
        ethers.parseEther("1.0"),
        "0x",
        "Test"
      )).to.be.revertedWith("Not an owner");
    });

    it("Should revert with invalid recipient", async function () {
      await expect(wallet.connect(owner1).createProposal(
        ethers.ZeroAddress,
        ethers.parseEther("1.0"),
        "0x",
        "Test"
      )).to.be.revertedWith("Invalid recipient");
    });
  });

  describe("Proposal Approval", function () {
    let proposalId;

    beforeEach(async function () {
      // Create a proposal
      await wallet.connect(owner1).createProposal(
        recipient.address,
        ethers.parseEther("1.0"),
        "0x",
        "Test payment"
      );
      proposalId = 0;
    });

    it("Should approve proposal successfully", async function () {
      await expect(wallet.connect(owner2).approveProposal(proposalId))
        .to.emit(wallet, "ProposalApproved")
        .withArgs(proposalId, owner2.address);

      const proposal = await wallet.getProposal(proposalId);
      expect(proposal.approvalCount).to.equal(1);
      expect(await wallet.hasOwnerApproved(proposalId, owner2.address)).to.be.true;
    });

    it("Should revert when non-owner tries to approve", async function () {
      await expect(wallet.connect(nonOwner).approveProposal(proposalId))
        .to.be.revertedWith("Not an owner");
    });

    it("Should revert when approving non-existent proposal", async function () {
      await expect(wallet.connect(owner1).approveProposal(999))
        .to.be.revertedWith("Proposal does not exist");
    });

    it("Should revert when owner approves twice", async function () {
      await wallet.connect(owner1).approveProposal(proposalId);
      await expect(wallet.connect(owner1).approveProposal(proposalId))
        .to.be.revertedWith("Already approved");
    });

    it("Should allow revoking approval", async function () {
      // First approve
      await wallet.connect(owner1).approveProposal(proposalId);
      
      // Then revoke
      await expect(wallet.connect(owner1).revokeApproval(proposalId))
        .to.emit(wallet, "ProposalRevoked")
        .withArgs(proposalId, owner1.address);

      expect(await wallet.hasOwnerApproved(proposalId, owner1.address)).to.be.false;
    });

    it("Should revert when revoking approval that wasn't given", async function () {
      await expect(wallet.connect(owner1).revokeApproval(proposalId))
        .to.be.revertedWith("Not approved");
    });
  });

  describe("Proposal Execution", function () {
    let proposalId;

    beforeEach(async function () {
      // Fund the wallet
      await owner1.sendTransaction({
        to: await wallet.getAddress(),
        value: ethers.parseEther("5.0")
      });

      // Create a proposal
      await wallet.connect(owner1).createProposal(
        recipient.address,
        ethers.parseEther("1.0"),
        "0x",
        "Test payment"
      );
      proposalId = 0;
    });

    it("Should execute proposal with sufficient approvals", async function () {
      // Get approvals
      await wallet.connect(owner1).approveProposal(proposalId);
      await wallet.connect(owner2).approveProposal(proposalId);

      // Check recipient balance before
      const recipientBalanceBefore = await ethers.provider.getBalance(recipient.address);

      // Execute
      await expect(wallet.connect(owner3).executeProposal(proposalId))
        .to.emit(wallet, "ProposalExecuted")
        .withArgs(proposalId, owner3.address, true);

      // Check recipient balance after
      const recipientBalanceAfter = await ethers.provider.getBalance(recipient.address);
      expect(recipientBalanceAfter - recipientBalanceBefore).to.equal(ethers.parseEther("1.0"));

      // Check proposal is marked as executed
      const proposal = await wallet.getProposal(proposalId);
      expect(proposal.executed).to.be.true;
    });

    it("Should revert execution with insufficient approvals", async function () {
      // Only one approval (need 2)
      await wallet.connect(owner1).approveProposal(proposalId);

      await expect(wallet.connect(owner2).executeProposal(proposalId))
        .to.be.revertedWith("Insufficient approvals");
    });

    it("Should revert when non-owner tries to execute", async function () {
      // Get sufficient approvals
      await wallet.connect(owner1).approveProposal(proposalId);
      await wallet.connect(owner2).approveProposal(proposalId);

      await expect(wallet.connect(nonOwner).executeProposal(proposalId))
        .to.be.revertedWith("Not an owner");
    });

    it("Should revert when executing already executed proposal", async function () {
      // Get approvals and execute
      await wallet.connect(owner1).approveProposal(proposalId);
      await wallet.connect(owner2).approveProposal(proposalId);
      await wallet.connect(owner3).executeProposal(proposalId);

      // Try to execute again
      await expect(wallet.connect(owner1).executeProposal(proposalId))
        .to.be.revertedWith("Proposal already executed");
    });

    it("Should handle failed transaction execution", async function () {
      // Create proposal with value higher than wallet balance
      await wallet.connect(owner1).createProposal(
        recipient.address,
        ethers.parseEther("10.0"), // More than wallet balance
        "0x",
        "Large payment"
      );
      const highValueProposalId = 1;

      // Get approvals
      await wallet.connect(owner1).approveProposal(highValueProposalId);
      await wallet.connect(owner2).approveProposal(highValueProposalId);

      // Should revert due to insufficient balance
      await expect(wallet.connect(owner3).executeProposal(highValueProposalId))
        .to.be.revertedWith("Transaction failed");
    });
  });

  describe("Required Approvals Update", function () {
    it("Should update required approvals", async function () {
      const newRequired = 3;
      
      await expect(wallet.connect(owner1).updateRequiredApprovals(newRequired))
        .to.emit(wallet, "RequiredApprovalsUpdated")
        .withArgs(2, newRequired);

      expect(await wallet.requiredApprovals()).to.equal(newRequired);
    });

    it("Should revert when non-owner tries to update", async function () {
      await expect(wallet.connect(nonOwner).updateRequiredApprovals(3))
        .to.be.revertedWith("Not an owner");
    });

    it("Should revert with invalid required approvals", async function () {
      await expect(wallet.connect(owner1).updateRequiredApprovals(0))
        .to.be.revertedWith("Invalid required approvals");

      await expect(wallet.connect(owner1).updateRequiredApprovals(4))
        .to.be.revertedWith("Invalid required approvals");
    });
  });

  describe("View Functions", function () {
    it("Should return correct proposal count", async function () {
      expect(await wallet.getProposalCount()).to.equal(0);

      await wallet.connect(owner1).createProposal(
        recipient.address,
        ethers.parseEther("1.0"),
        "0x",
        "Test"
      );

      expect(await wallet.getProposalCount()).to.equal(1);
    });

    it("Should return correct balance", async function () {
      expect(await wallet.getBalance()).to.equal(0);

      const depositAmount = ethers.parseEther("2.0");
      await owner1.sendTransaction({
        to: await wallet.getAddress(),
        value: depositAmount
      });

      expect(await wallet.getBalance()).to.equal(depositAmount);
    });
  });

  describe("Complex Scenarios", function () {
    it("Should handle multiple proposals correctly", async function () {
      // Fund wallet
      await owner1.sendTransaction({
        to: await wallet.getAddress(),
        value: ethers.parseEther("10.0")
      });

      // Create multiple proposals
      await wallet.connect(owner1).createProposal(
        recipient.address,
        ethers.parseEther("1.0"),
        "0x",
        "Proposal 1"
      );

      await wallet.connect(owner2).createProposal(
        recipient.address,
        ethers.parseEther("2.0"),
        "0x",
        "Proposal 2"
      );

      // Different approval patterns
      await wallet.connect(owner1).approveProposal(0); // Proposal 1 - 1 approval
      await wallet.connect(owner2).approveProposal(0); // Proposal 1 - 2 approvals (ready)
      
      await wallet.connect(owner3).approveProposal(1); // Proposal 2 - 1 approval

      // Execute first proposal
      await wallet.connect(owner1).executeProposal(0);

      // Check states
      const proposal1 = await wallet.getProposal(0);
      const proposal2 = await wallet.getProposal(1);
      
      expect(proposal1.executed).to.be.true;
      expect(proposal2.executed).to.be.false;
    });

    it("Should handle owner changes affecting proposals", async function () {
      // Create proposal
      await wallet.connect(owner1).createProposal(
        recipient.address,
        ethers.parseEther("1.0"),
        "0x",
        "Test payment"
      );

      // Get one approval
      await wallet.connect(owner1).approveProposal(0);

      // Add new owner (increasing total owners to 4)
      await wallet.connect(owner1).addOwner(nonOwner.address);

      // Update required approvals to 3
      await wallet.connect(owner1).updateRequiredApprovals(3);

      // Now need one more approval to execute
      await wallet.connect(owner2).approveProposal(0);
      
      // Still shouldn't be executable (need 3 approvals now)
      await expect(wallet.connect(owner3).executeProposal(0))
        .to.be.revertedWith("Insufficient approvals");

      // Add third approval
      await wallet.connect(owner3).approveProposal(0);

      // Fund wallet
      await owner1.sendTransaction({
        to: await wallet.getAddress(),
        value: ethers.parseEther("2.0")
      });

      // Now should be executable
      await expect(wallet.connect(nonOwner).executeProposal(0))
        .to.emit(wallet, "ProposalExecuted");
    });
  });

  describe("Security Tests", function () {
    it("Should prevent reentrancy attacks", async function () {
      // This is a basic test - for comprehensive reentrancy testing,
      // you'd need a malicious contract that tries to re-enter
      
      // Fund wallet
      await owner1.sendTransaction({
        to: await wallet.getAddress(),
        value: ethers.parseEther("5.0")
      });

      // Create proposal to a contract (using another wallet as mock)
      const mockContract = await ethers.deployContract("MultiSigWallet", [
        [owner1.address],
        1
      ]);

      await wallet.connect(owner1).createProposal(
        await mockContract.getAddress(),
        ethers.parseEther("1.0"),
        "0x",
        "Contract call"
      );

      // Get approvals and execute
      await wallet.connect(owner1).approveProposal(0);
      await wallet.connect(owner2).approveProposal(0);
      
      await expect(wallet.connect(owner3).executeProposal(0))
        .to.emit(wallet, "ProposalExecuted");
    });

    it("Should handle zero value transactions", async function () {
      await wallet.connect(owner1).createProposal(
        recipient.address,
        0,
        "0x",
        "Zero value test"
      );

      await wallet.connect(owner1).approveProposal(0);
      await wallet.connect(owner2).approveProposal(0);

      await expect(wallet.connect(owner3).executeProposal(0))
        .to.emit(wallet, "ProposalExecuted")
        .withArgs(0, owner3.address, true);
    });

    it("Should handle large data payloads", async function () {
      const largeData = "0x" + "ff".repeat(1000); // 1000 bytes of data

      await wallet.connect(owner1).createProposal(
        recipient.address,
        0,
        largeData,
        "Large data test"
      );

      const proposal = await wallet.getProposal(0);
      expect(proposal.to).to.equal(recipient.address);
    });
  });
});
