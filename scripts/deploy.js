const hre = require("hardhat");

async function main() {
  console.log("Starting deployment of MultiSigWallet...");

  // Get signers (accounts)
  const signers = await hre.ethers.getSigners();
  console.log("Deploying with account:", signers[0].address);

  // Default configuration - can be modified based on requirements
  const owners = [
    signers[0].address,
    // Add more owner addresses as needed
    // Example: "0x70997970C51812dc3A010C7d01b50e0d17dc79C8",
    // Example: "0x3C44CdDdB6a900fa2b585dd299e03d12FA4293BC"
  ];

  // For demo purposes, we'll add two more addresses if we have them
  if (signers.length >= 3) {
    owners.push(signers[1].address);
    owners.push(signers[2].address);
  }

  const requiredApprovals = Math.ceil(owners.length / 2); // Require majority approval

  console.log("Configuration:");
  console.log("  Owners:", owners);
  console.log("  Required Approvals:", requiredApprovals);

  // Deploy the contract
  const MultiSigWallet = await hre.ethers.getContractFactory("MultiSigWallet");
  const wallet = await MultiSigWallet.deploy(owners, requiredApprovals);

  await wallet.waitForDeployment();
  const walletAddress = await wallet.getAddress();

  console.log("MultiSigWallet deployed to:", walletAddress);

  // Verify contract on Etherscan (if not on localhost/hardhat network)
  if (hre.network.name !== "localhost" && hre.network.name !== "hardhat") {
    console.log("Waiting for block confirmations...");
    await wallet.deploymentTransaction().wait(6); // Wait for 6 block confirmations

    console.log("Verifying contract on Etherscan...");
    try {
      await hre.run("verify:verify", {
        address: walletAddress,
        constructorArguments: [owners, requiredApprovals],
      });
      console.log("Contract verified successfully!");
    } catch (error) {
      console.log("Verification failed:", error.message);
    }
  }

  // Save deployment information
  const fs = require("fs");
  const deploymentInfo = {
    network: hre.network.name,
    address: walletAddress,
    owners: owners,
    requiredApprovals: requiredApprovals,
    deployedAt: new Date().toISOString(),
    deployer: signers[0].address,
  };

  const deploymentsDir = "./deployments";
  if (!fs.existsSync(deploymentsDir)) {
    fs.mkdirSync(deploymentsDir);
  }

  fs.writeFileSync(
    `${deploymentsDir}/${hre.network.name}.json`,
    JSON.stringify(deploymentInfo, null, 2)
  );

  console.log("Deployment information saved to:", `${deploymentsDir}/${hre.network.name}.json`);
}

main()
  .then(() => process.exit(0))
  .catch((error) => {
    console.error(error);
    process.exit(1);
  });
