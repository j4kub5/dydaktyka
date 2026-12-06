# Digital Law and Technology — Knowledge Review

## Digital Identity

### What is the purpose of authentication?
- [ ] To declare a person's identity.
- [x] To verify a person's identity claim.
- [ ] To sign a document electronically.
- [ ] To certify an organisation's documents.

> Explanation: Authentication verifies a claimed identity, for example using a password or biometric factor. Identification establishes or claims an identity; electronic signing expresses a signing intention; electronic sealing helps establish organisational origin and integrity.

### Which electronic signature has the legal effect of a handwritten signature under EU law?
- [ ] A simple electronic signature.
- [ ] An advanced electronic signature.
- [x] A qualified electronic signature.
- [ ] A scanned handwritten signature.

> Explanation: Under Article 25(2) of eIDAS, a qualified electronic signature has the equivalent legal effect of a handwritten signature. Simple and advanced signatures can have legal effects but do not automatically receive this equivalence. A scanned signature is not inherently qualified.

### What does an electronic seal primarily help establish?
- [ ] The person's agreement to a contract.
- [ ] The exact time a document was created.
- [ ] The identity of a website visitor.
- [x] The organisational origin of a document.

> Explanation: Electronic seals help establish the origin and integrity of data issued by a legal person. A person's agreement concerns electronic signatures; proof of time concerns timestamps; identifying website visitors requires other identification methods.

### A website needs to check whether a user is over 18. Which method best protects privacy?
- [x] Selective disclosure of age eligibility.
- [ ] Uploading a complete identity document.
- [ ] Sharing a full personal data profile.
- [ ] Publishing a verified birth certificate.

> Explanation: Selective disclosure can provide confirmation that the user meets an age threshold without revealing their birth date or other unnecessary information. The other methods expose substantially more personal data.

### What does EU law say about using the European Digital Identity Wallet?
- [ ] It is mandatory for public services.
- [x] It is voluntary for individual users.
- [ ] It is compulsory for online banking.
- [ ] It is required for cross-border travel.

> Explanation: Under the amended eIDAS Regulation, use of the EU Digital Identity Wallet is voluntary. Certain service providers must accept it in specified circumstances, but citizens are not obliged to use it. It does not replace all other identification methods or travel documents.

## MiCA Regulation

### Which activity is a regulated crypto-asset service under MiCA?
- [ ] Issuing tokens solely for one's own account.
- [ ] Mining cryptocurrency solely for oneself.
- [x] Safekeeping crypto-assets for clients.
- [ ] Purchasing tokens as a private investment.

> Explanation: Custody and administration of crypto-assets on behalf of clients is a regulated service under MiCA. Token issuance, proprietary mining and private investment do not, by themselves, constitute crypto-asset services provided to clients.

### What does MiCA passporting allow an authorised crypto-asset service provider to do?
- [x] Provide authorised services across the EU after notification.
- [ ] Operate without complying with consumer protection rules.
- [ ] Issue banking licences in other Member States.
- [ ] Offer financial instruments outside existing securities rules.

> Explanation: MiCA allows an authorised CASP to provide services across Member States through the Article 65 notification procedure. Passporting does not remove regulatory obligations, grant banking-licensing powers or exempt financial instruments from their applicable legislation.

### A CASP sells crypto-assets to clients for euros from its own inventory. What service is this?
- [ ] Operating a crypto-asset trading platform.
- [ ] Receiving and transmitting client orders.
- [ ] Managing crypto-asset portfolios.
- [x] Exchanging crypto-assets for funds.

> Explanation: Exchange for funds involves a provider dealing with clients using its own capital. A trading platform matches third-party interests; order transmission forwards orders; portfolio management involves managing investments for clients.

### Which risk remains despite MiCA's investor safeguards?
- [ ] A complete absence of custody rules.
- [x] Losses caused by falling crypto-asset prices.
- [ ] A general exemption from conflict-of-interest rules.
- [ ] A general absence of client complaint procedures.

> Explanation: MiCA regulates custody, conflicts of interest and complaint handling, but it does not protect investors against ordinary market-price declines. Regulatory safeguards do not eliminate the investment risk of crypto-assets.

### Before giving personalised crypto-asset advice, what must a CASP assess?
- [ ] The client's preferred blockchain protocol.
- [ ] The client's ability to validate new blocks.
- [x] The suitability of the investment for the client.
- [ ] The profitability of the proposed crypto-asset.

> Explanation: Article 81 of MiCA requires suitability assessments involving knowledge, experience, financial circumstances and investment objectives. Technical preferences and validation abilities do not replace suitability, and future profitability cannot be guaranteed.

## European Accessibility Act

### What type of EU legal act is the European Accessibility Act?
- [x] A directive requiring national implementation.
- [ ] A regulation replacing all national legislation.
- [ ] A recommendation without binding requirements.
- [ ] A treaty governing the European institutions.

> Explanation: The EAA is Directive (EU) 2019/882, requiring Member States to implement its requirements in national law. It is neither a directly applicable regulation, a non-binding recommendation nor a treaty.

### What is the main objective of the European Accessibility Act?
- [ ] To harmonise banking interest rates.
- [ ] To standardise digital identity systems.
- [ ] To unify consumer taxation procedures.
- [x] To harmonise accessibility requirements.

> Explanation: The EAA seeks to remove barriers to accessible products and services arising from differing national rules. It does not harmonise interest rates, establish digital identity systems or unify taxation.

### Which financial activity falls within the EAA's scope?
- [ ] Wholesale interbank lending.
- [x] Consumer payment services.
- [ ] Institutional derivatives clearing.
- [ ] Sovereign bond issuance.

> Explanation: Consumer banking services, including payment services, fall within the EAA. The other activities are not included merely because they involve financial transactions; the directive specifies which products and services it covers.

### Under the EAA, consumer banking information must not exceed which CEFR language complexity level?
- [ ] A2
- [ ] B1
- [x] B2
- [ ] C1

> Explanation: Annex I of Directive (EU) 2019/882 specifies a maximum complexity of B2 (upper intermediate) for consumer banking information. A2 and B1 are more restrictive levels, while C1 would permit more complex language than the directive allows.

### Who is expressly exempt from the EAA's service-accessibility requirements?
- [x] Microenterprises providing covered services.
- [ ] All microenterprises manufacturing covered products.
- [ ] All banks offering exclusively online services.
- [ ] All companies employing fewer than 50 people.

> Explanation: Article 4(5) exempts microenterprises providing services from the specified accessibility requirements. The exemption does not automatically cover manufacturers of products, online banks or every company with fewer than 50 employees. A microenterprise is defined using both employee and financial thresholds.

## Blockchain Technology

### What makes changes to an earlier blockchain block detectable?
- [ ] The recording of transaction timestamps alone.
- [ ] The encryption of every transaction record.
- [ ] The verification of current token prices.
- [x] Cryptographic links between successive blocks.

> Explanation: Blocks are linked using cryptographic hashes, so changing earlier data disrupts the links and becomes detectable. Timestamps, encryption and market prices do not independently provide this chain-integrity mechanism.

### What is the primary purpose of blockchain consensus?
- [ ] To determine which data must be encrypted.
- [x] To agree which updates enter the shared ledger.
- [ ] To distribute private keys among all users.
- [ ] To determine whether contracts are legally binding.

> Explanation: Consensus mechanisms enable network participants to agree on accepted ledger updates. Encryption, private-key distribution and legal enforceability are separate questions that consensus does not itself resolve.

### When does a blockchain smart contract typically execute?
- [x] When its programmed conditions are satisfied.
- [ ] When a court approves the underlying agreement.
- [ ] When every participant signs a paper contract.
- [ ] When a bank manually authorises the transaction.

> Explanation: A smart contract is executable code that performs defined operations when programmed conditions are met. It does not inherently require a court, paper signatures or bank approval. Its automatic execution does not, by itself, establish legal enforceability.

### Who can validate blocks in a permissioned blockchain?
- [ ] Everyone with an internet connection.
- [ ] Anyone holding a cryptocurrency token.
- [x] Participants authorised by the network.
- [ ] Only a government regulatory authority.

> Explanation: Permissioned blockchains restrict participation in validation to authorised entities. Unlike open permissionless systems, they need not admit everyone or every token holder. Government regulators may participate, but they are not necessarily the validators.

### What is generally true of transaction data on a public blockchain?
- [ ] All transaction details are automatically encrypted.
- [ ] Only validators can read confirmed transactions.
- [ ] Transactions disappear once their blocks are final.
- [x] Transaction records may be publicly visible.

> Explanation: Many public blockchains expose transaction records, even when participants use pseudonymous addresses. Cryptographic hashing does not automatically provide confidentiality; reading the ledger is not restricted to validators; and confirmed records ordinarily remain part of the ledger.
