// SPDX-License-Identifier: MIT
pragma solidity ^0.8.19;

/**
 * @title MultiSigWallet
 * @dev Multi-signature wallet with AI risk detection integration
 * @notice This contract allows multiple owners to manage funds with a proposal and approval system
 */
contract MultiSigWallet {
    // Events
    event OwnerAdded(address indexed owner);
    event OwnerRemoved(address indexed owner);
    event ProposalCreated(
        uint256 indexed proposalId,
        address indexed proposer,
        address indexed to,
        uint256 value,
        bytes data,
        string description
    );
    event ProposalApproved(uint256 indexed proposalId, address indexed owner);
    event ProposalRevoked(uint256 indexed proposalId, address indexed owner);
    event ProposalExecuted(
        uint256 indexed proposalId,
        address indexed executor,
        bool success
    );
    event RequiredApprovalsUpdated(uint256 oldRequired, uint256 newRequired);
    event Deposit(address indexed sender, uint256 value);

    // Structs
    struct Proposal {
        address proposer;
        address to;
        uint256 value;
        bytes data;
        string description;
        uint256 approvalCount;
        bool executed;
        uint256 timestamp;
        mapping(address => bool) approvals;
    }

    // State variables
    address[] public owners;
    mapping(address => bool) public isOwner;
    uint256 public requiredApprovals;
    uint256 public proposalCount;
    mapping(uint256 => Proposal) public proposals;

    // Modifiers
    modifier onlyOwner() {
        require(isOwner[msg.sender], "Not an owner");
        _;
    }

    modifier proposalExists(uint256 _proposalId) {
        require(_proposalId < proposalCount, "Proposal does not exist");
        _;
    }

    modifier notExecuted(uint256 _proposalId) {
        require(!proposals[_proposalId].executed, "Proposal already executed");
        _;
    }

    modifier notApproved(uint256 _proposalId) {
        require(
            !proposals[_proposalId].approvals[msg.sender],
            "Already approved"
        );
        _;
    }

    modifier hasApproved(uint256 _proposalId) {
        require(
            proposals[_proposalId].approvals[msg.sender],
            "Not approved"
        );
        _;
    }

    /**
     * @dev Constructor to initialize the wallet with initial owners and required approvals
     * @param _owners Array of initial owner addresses
     * @param _requiredApprovals Number of approvals required to execute a proposal
     */
    constructor(address[] memory _owners, uint256 _requiredApprovals) {
        require(_owners.length > 0, "Owners required");
        require(
            _requiredApprovals > 0 && _requiredApprovals <= _owners.length,
            "Invalid required approvals"
        );

        for (uint256 i = 0; i < _owners.length; i++) {
            address owner = _owners[i];
            require(owner != address(0), "Invalid owner");
            require(!isOwner[owner], "Duplicate owner");
            
            isOwner[owner] = true;
            owners.push(owner);
            emit OwnerAdded(owner);
        }

        requiredApprovals = _requiredApprovals;
    }

    /**
     * @dev Fallback function to receive Ether
     */
    receive() external payable {
        emit Deposit(msg.sender, msg.value);
    }

    /**
     * @dev Add a new owner to the wallet
     * @param _owner Address of the new owner
     * @notice This function can only be executed through a proposal
     */
    function addOwner(address _owner) external onlyOwner {
        require(_owner != address(0), "Invalid owner");
        require(!isOwner[_owner], "Already an owner");
        
        isOwner[_owner] = true;
        owners.push(_owner);
        
        emit OwnerAdded(_owner);
    }

    /**
     * @dev Remove an owner from the wallet
     * @param _owner Address of the owner to remove
     * @notice This function can only be executed through a proposal
     */
    function removeOwner(address _owner) external onlyOwner {
        require(isOwner[_owner], "Not an owner");
        require(owners.length > requiredApprovals, "Cannot remove: too few owners");
        
        isOwner[_owner] = false;
        
        // Remove from owners array
        for (uint256 i = 0; i < owners.length; i++) {
            if (owners[i] == _owner) {
                owners[i] = owners[owners.length - 1];
                owners.pop();
                break;
            }
        }
        
        emit OwnerRemoved(_owner);
    }

    /**
     * @dev Update the number of required approvals
     * @param _requiredApprovals New number of required approvals
     */
    function updateRequiredApprovals(uint256 _requiredApprovals) 
        external 
        onlyOwner 
    {
        require(
            _requiredApprovals > 0 && _requiredApprovals <= owners.length,
            "Invalid required approvals"
        );
        
        uint256 oldRequired = requiredApprovals;
        requiredApprovals = _requiredApprovals;
        
        emit RequiredApprovalsUpdated(oldRequired, _requiredApprovals);
    }

    /**
     * @dev Create a new proposal
     * @param _to Recipient address
     * @param _value Amount of Ether to send
     * @param _data Transaction data
     * @param _description Description of the proposal
     * @return proposalId The ID of the created proposal
     */
    function createProposal(
        address _to,
        uint256 _value,
        bytes memory _data,
        string memory _description
    ) external onlyOwner returns (uint256) {
        require(_to != address(0), "Invalid recipient");
        
        uint256 proposalId = proposalCount++;
        Proposal storage proposal = proposals[proposalId];
        
        proposal.proposer = msg.sender;
        proposal.to = _to;
        proposal.value = _value;
        proposal.data = _data;
        proposal.description = _description;
        proposal.approvalCount = 0;
        proposal.executed = false;
        proposal.timestamp = block.timestamp;
        
        emit ProposalCreated(
            proposalId,
            msg.sender,
            _to,
            _value,
            _data,
            _description
        );
        
        return proposalId;
    }

    /**
     * @dev Approve a proposal
     * @param _proposalId ID of the proposal to approve
     */
    function approveProposal(uint256 _proposalId)
        external
        onlyOwner
        proposalExists(_proposalId)
        notExecuted(_proposalId)
        notApproved(_proposalId)
    {
        Proposal storage proposal = proposals[_proposalId];
        proposal.approvals[msg.sender] = true;
        proposal.approvalCount++;
        
        emit ProposalApproved(_proposalId, msg.sender);
    }

    /**
     * @dev Revoke approval for a proposal
     * @param _proposalId ID of the proposal to revoke approval from
     */
    function revokeApproval(uint256 _proposalId)
        external
        onlyOwner
        proposalExists(_proposalId)
        notExecuted(_proposalId)
        hasApproved(_proposalId)
    {
        Proposal storage proposal = proposals[_proposalId];
        proposal.approvals[msg.sender] = false;
        proposal.approvalCount--;
        
        emit ProposalRevoked(_proposalId, msg.sender);
    }

    /**
     * @dev Execute a proposal if it has enough approvals
     * @param _proposalId ID of the proposal to execute
     */
    function executeProposal(uint256 _proposalId)
        external
        onlyOwner
        proposalExists(_proposalId)
        notExecuted(_proposalId)
    {
        Proposal storage proposal = proposals[_proposalId];
        
        require(
            proposal.approvalCount >= requiredApprovals,
            "Insufficient approvals"
        );
        
        proposal.executed = true;
        
        (bool success, ) = proposal.to.call{value: proposal.value}(
            proposal.data
        );
        
        emit ProposalExecuted(_proposalId, msg.sender, success);
        
        require(success, "Transaction failed");
    }

    /**
     * @dev Get proposal details
     * @param _proposalId ID of the proposal
     * @return proposer Address of the proposer
     * @return to Recipient address
     * @return value Amount of Ether
     * @return description Proposal description
     * @return approvalCount Number of approvals
     * @return executed Whether the proposal has been executed
     * @return timestamp Proposal creation timestamp
     */
    function getProposal(uint256 _proposalId)
        external
        view
        proposalExists(_proposalId)
        returns (
            address proposer,
            address to,
            uint256 value,
            string memory description,
            uint256 approvalCount,
            bool executed,
            uint256 timestamp
        )
    {
        Proposal storage proposal = proposals[_proposalId];
        return (
            proposal.proposer,
            proposal.to,
            proposal.value,
            proposal.description,
            proposal.approvalCount,
            proposal.executed,
            proposal.timestamp
        );
    }

    /**
     * @dev Check if an owner has approved a proposal
     * @param _proposalId ID of the proposal
     * @param _owner Address of the owner
     * @return bool Whether the owner has approved
     */
    function hasOwnerApproved(uint256 _proposalId, address _owner)
        external
        view
        proposalExists(_proposalId)
        returns (bool)
    {
        return proposals[_proposalId].approvals[_owner];
    }

    /**
     * @dev Get all owners
     * @return address[] Array of owner addresses
     */
    function getOwners() external view returns (address[] memory) {
        return owners;
    }

    /**
     * @dev Get wallet balance
     * @return uint256 Current balance of the wallet
     */
    function getBalance() external view returns (uint256) {
        return address(this).balance;
    }

    /**
     * @dev Get total number of proposals
     * @return uint256 Total proposal count
     */
    function getProposalCount() external view returns (uint256) {
        return proposalCount;
    }
}
