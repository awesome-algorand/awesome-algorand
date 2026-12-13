# Awesome Algorand [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> Algorand is an open-source, post-quantum-ready Layer-1 Blockchain with instant finality, native Falcon-1024 accounts, and institutional-grade smart contract and agentic commerce infrastructure.

A curated list of production-grade Algorand tools, Post-Quantum security libraries, AlgoKit packages, AI & agentic infrastructure, SDKs, wallets, and ecosystem resources.

## Contents

- [Core Resources](#core-resources)
  - [Official Resources](#official-resources)
  - [AlgoKit](#algokit)
  - [AlgoKit Templates](#algokit-templates)
- [Post-Quantum Cryptography & Security](#post-quantum-cryptography--security)
  - [Post-Quantum Libraries & Protocol](#post-quantum-libraries--protocol)
  - [Institutional Custody & Key Management](#institutional-custody--key-management)
  - [Security Auditing Services](#security-auditing-services)
- [AI & Agentic Infrastructure](#ai--agentic-infrastructure)
- [Development & Tools](#development--tools)
  - [Smart Contract Compilers & Frameworks](#smart-contract-compilers--frameworks)
  - [Language SDKs & Libraries](#language-sdks--libraries)
  - [Testing & Debugging](#testing--debugging)
  - [IDEs & CLI](#ides--cli)
  - [Deployment & Environment](#deployment--environment)
- [Wallets & Asset Interaction](#wallets--asset-interaction)
  - [Wallet Providers](#wallet-providers)
  - [Wallet Development](#wallet-development)
  - [Blockchain Explorers](#blockchain-explorers)
  - [Portfolio Trackers](#portfolio-trackers)
  - [Name Services](#name-services)
- [Infrastructure & Ecosystem Services](#infrastructure--ecosystem-services)
  - [Nodes & Consensus Participation](#nodes--consensus-participation)
  - [Blockchain Bridges](#blockchain-bridges)
  - [Oracles](#oracles)
  - [Metrics and Analytics Services](#metrics-and-analytics-services)
- [SSI, DID and Verifiable Credentials](#ssi-did-and-verifiable-credentials)
- [Application Platforms & Ecosystem](#application-platforms--ecosystem)
  - [DeFi Platforms](#defi-platforms)
  - [NFT Marketplaces](#nft-marketplaces)
  - [Prediction Markets](#prediction-markets)
  - [Governance & Voting](#governance--voting)
  - [Subscription Management](#subscription-management)
- [Learning & Community Resources](#learning--community-resources)
  - [Workshops & Courses](#workshops--courses)
  - [Community Tools & Projects](#community-tools--projects)
- [Standards](#standards)
  - [Algorand Request for Comments](#algorand-request-for-comments)
- [Archived](#archived)

## Core Resources

### Official Resources

> Official portals, protocol specifications, and community channels for Algorand.

- [Algorand](https://algorand.co/) - Official Algorand website covering the protocol, post-quantum roadmap, and institutional adoption.
- [Algorand Developer Portal](https://dev.algorand.co/) - Official developer documentation, guides, and API references ([open-source repo](https://github.com/algorandfoundation/devportal)).
- [Algorand Discord](https://discord.com/invite/YgPTCVk) - Official Algorand developer and community Discord server.
- [Algorand FAQ](https://algorand.co/faqs-about-algorand) - Frequently asked questions maintained by the Algorand Foundation.
- [Algorand Protocol Specs](https://github.com/algorandfoundation/specs) - Protocol-level specification documents for the Algorand network.

### AlgoKit

> AlgoKit is the official end-to-end developer suite maintained by the Algorand Foundation for building, testing, and deploying Algorand applications.

- [AlgoKit Docs](https://dev.algorand.co/algokit/algokit-intro/) - Official AlgoKit documentation and getting-started guides.
- [algokit-avm-vscode-debugger](https://github.com/algorandfoundation/algokit-avm-vscode-debugger) - VSCode extension for line-by-line debugging of Algorand Python, TypeScript, and TEAL smart contracts via AVM traces.
- [algokit-cli](https://github.com/algorandfoundation/algokit-cli) - One-stop CLI for bootstrapping, running LocalNet, and deploying Algorand projects.
- [algokit-client-generator-py](https://github.com/algorandfoundation/algokit-client-generator-py) - Typed smart contract client generator for Python.
- [algokit-core](https://github.com/algorandfoundation/algokit-core) - Multi-language Rust core primitives and FFI bindings powering AlgoKit tooling.
- [algokit-lora](https://lora.algokit.io/mainnet) - Visual explorer and app builder for inspecting state, deploying contracts, and crafting transactions ([source](https://github.com/algorandfoundation/algokit-lora)).
- [algokit-py](https://github.com/algorandfoundation/algokit-py) - Official AlgoKit Python monorepo.
- [algokit-ts](https://github.com/algorandfoundation/algokit-ts) - Official AlgoKit TypeScript monorepo combining Utils, Subscriber, and Client Generator.
- [algokit-utils-py](https://github.com/algorandfoundation/algokit-utils-py) - High-level Python utility library for Algorand transactions, ASAs, and smart contracts.
- [algorand-python-testing](https://github.com/algorandfoundation/algorand-python-testing) - Python unit testing framework for Algorand Python smart contracts without running a node.
- [algorand-TypeScript-testing](https://github.com/algorandfoundation/algorand-TypeScript-testing) - TypeScript unit testing framework for Algorand TypeScript smart contracts without running a node.
- [puya](https://github.com/algorandfoundation/puya) - Official Python to TEAL compiler targeting the Algorand Virtual Machine (AVM).
- [puya-sol](https://github.com/algorandfoundation/puya-sol) - Solidity frontend for the Puya compiler targeting the Algorand Virtual Machine (AVM).
- [puya-ts](https://github.com/algorandfoundation/puya-ts) - Official TypeScript to TEAL compiler frontend built on Puya.

### AlgoKit Templates

> Official production-ready starter templates for bootstrapping Algorand applications. Refer to [Creating AlgoKit Templates](https://dev.algorand.co/algokit/custom-algokit-templates) to author custom templates.

- [algokit-fullstack-template](https://github.com/algorandfoundation/algokit-fullstack-template) - Fullstack baseline combining smart contracts and a web frontend in one workspace.
- [algokit-python-template](https://github.com/algorandfoundation/algokit-python-template) - Starter template for Algorand Python smart contract projects.
- [algokit-react-frontend-template](https://github.com/algorandfoundation/algokit-react-frontend-template) - React frontend baseline with Algorand wallet and typed client integration.
- [algokit-TypeScript-template](https://github.com/algorandfoundation/algokit-TypeScript-template) - Starter template for Algorand TypeScript smart contract projects.

## Post-Quantum Cryptography & Security

> Algorand leads Layer-1 post-quantum readiness with Falcon-signed State Proofs, native Falcon-1024 accounts (Algorand 5.0+), and institutional quantum-safe custody infrastructure.

### Post-Quantum Libraries & Protocol

- [Algorand Post-Quantum Track Record](https://algorand.co/post-quantum-track-record-algorand) - Overview of Algorand's post-quantum security roadmap, State Proofs, and enterprise quantum-safe infrastructure.
- [falcon](https://github.com/algorand/falcon) - Official Go implementation of the NIST-selected Falcon post-quantum signature scheme used by Algorand.
- [falcon-py](https://github.com/algorandfoundation/falcon-py) - Python bindings for Algorand Falcon-1024 post-quantum signatures.
- [falcon-ts-wasm](https://github.com/algorandfoundation/falcon-ts-wasm) - TypeScript and WebAssembly library for Falcon-1024 post-quantum signing in browsers and Node.js.
- [Post-Quantum Accounts Guide](https://dev.algorand.co/concepts/accounts/post-quantum/) - Official developer documentation for native Falcon-1024 post-quantum accounts on Algorand.
- [react-native-falcon](https://github.com/algorandfoundation/react-native-falcon) - React Native bindings for Falcon-1024 post-quantum cryptography in mobile wallets.
- [Smart Contract Security Best Practices](https://github.com/algorand-devrel/Smart-Contract-Security-Best-Practices) - Practical security reference for Algorand TypeScript and Algorand Python smart contracts.

### Institutional Custody & Key Management

- [intermezzo](https://github.com/algorandfoundation/intermezzo) - Institutional Algorand KMS integration backed by HashiCorp Vault with REST API and CLI modes.
- [xchain-accounts](https://github.com/algorandfoundation/xchain-accounts) - EVM account abstraction on Algorand via ECDSA signature verification.
- [xHD-Wallet-API-ts](https://github.com/algorandfoundation/xHD-Wallet-API-ts) - TypeScript implementation of BIP32-Ed25519 hierarchical deterministic keys for ARC-52.

### Security Auditing Services

> Independent security firms offering Algorand smart contract and protocol audits. Listing is informational and not an endorsement.

- [Certik](https://www.certik.com/ecosystems/algorand) - Smart contract audits and security analytics for Algorand projects.
- [ImmuneBytes](https://www.immunebytes.com) - Smart contract security auditing services for Algorand applications.
- [Kudelski Security](https://kudelskisecurity.com) - Enterprise Blockchain security assessment, architecture review, and smart contract audits.
- [Runtime Verification](https://runtimeverification.com/smartcontract) - Formal verification and smart contract auditing for Algorand DeFi protocols.
- [Ulam Labs](https://ulam.io/software-services/) - Blockchain engineering and smart contract auditing for Algorand.
- [Vantage Point Security](https://www.vpsec.io/) - Smart contract, wallet, and penetration testing audits for the Algorand ecosystem ([published reports](https://github.com/vantagepointreports/releases)).

## AI & Agentic Infrastructure

> Protocols, MCP servers, Agent Skills, and x402 payment tooling built for autonomous AI agents operating on Algorand.

- [AC2](https://github.com/algorandfoundation/ac2) - Agentic Communication and Control Protocol by the Algorand Foundation for user-controlled AI agent authorization and signing boundaries.
- [AlgoChat](https://github.com/corvid-agent/corvid-agent-chat) - Encrypted peer-to-peer chat client using Algorand transactions and PSK ratcheting.
- [algorand-agent-skills](https://github.com/algorandfoundation/algorand-agent-skills) - Canonical collection of Agent Skills for AI-assisted development on Algorand.
- [algorand-mcp](https://github.com/GoPlausible/algorand-mcp) - Algorand Model Context Protocol (MCP) server and client by GoPlausible.
- [algorand-remote-mcp](https://github.com/GoPlausible/algorand-remote-mcp) - Remote SSE Algorand MCP server deployed as a Cloudflare Worker.
- [arcontextify](https://github.com/aorumbayev/arcontextify) - Algorand ARC-56 app spec to MCP server converter.
- [corvid-agent](https://github.com/corvid-agent/corvid-agent) - Autonomous AI agent platform built on Algorand with encrypted on-chain messaging.
- [Predge](https://api.predge.io/.well-known/x402) - Polymarket whale trades, wallet scores, and smart-money signals for AI agents paid per call over x402 in Algorand USDC.
- [presign-guard-wallet](https://www.npmjs.com/package/presign-guard-wallet) - AI agent wallet with spending limits and pre-sign risk checks for x402 USDC payments on Algorand.
- [VibeKit](https://github.com/gabrielkuettel/vibekit) - CLI and MCP server giving AI coding assistants the skills and tools to build on Algorand.
- [WAD-26-x402-demo](https://github.com/algorandfoundation/WAD-26-x402-demo) - Reference x402-gated API demo with React client, Express merchant server, and custom Algorand facilitator.
- [x402 on Algorand](https://x402-doctor.fizzl.eu/algorand) - Daily-checked status index of x402 endpoints accepting USDC on Algorand with seller and per-call pricing.
- [x402-demo](https://github.com/algorandfoundation/x402-demo) - Official Algorand Foundation reference implementation of the x402 payment protocol on Algorand.

## Development & Tools

### Smart Contract Compilers & Frameworks

- [avm-semantics](https://github.com/runtimeverification/avm-semantics) - Formal K-framework semantics of the Algorand Virtual Machine and TEAL for verification.
- [d-asa](https://github.com/cusma/d-asa) - Debt Algorand Standard Application reference implementations conforming to ACTUS financial standards.
- [tealish](https://tealish.tinyman.org/en/latest/) - Readable procedural language compiling to TEAL for fine-grained AVM control.
- [TEALScript](https://github.com/algorand-devrel/TEALScript) - TypeScript-based smart contract compiler for Algorand.

### Language SDKs & Libraries

#### Dart

- [dart-algorand-sdk](https://pub.dev/packages/algorand_dart) - Dart and Flutter SDK for Algorand.

#### Go

- [conduit](https://github.com/algorand/conduit) - Algorand's modular data pipeline framework for streaming blocks and state.
- [go-algorand](https://github.com/algorand/go-algorand) - Official Go implementation of the Algorand node protocol.
- [go-algorand-sdk](https://github.com/algorand/go-algorand-sdk) - Official Algorand Go SDK.
- [indexer](https://github.com/algorand/indexer) - Official searchable Blockchain history and current state indexer.

#### Java

- [java-algorand-sdk](https://github.com/algorand/java-algorand-sdk) - Official Algorand Java SDK.

#### JavaScript & TypeScript

- [algonaut.js](https://github.com/thencc/algonautjs) - Frontend-friendly TypeScript wrapper around the Algorand SDK.
- [asa-metadata-registry-ts](https://github.com/algorandfoundation/asa-metadata-registry-ts) - Official TypeScript SDK for the ARC-89 ASA Metadata Registry.
- [defly-connect](https://github.com/blockshake-io/defly-connect) - JavaScript SDK for integrating Defly Wallet into web applications.
- [js-algorand-sdk](https://github.com/algorand/js-algorand-sdk) - Official Algorand JavaScript and TypeScript SDK.
- [perawallet-connect](https://github.com/perawallet/connect) - JavaScript SDK for integrating Pera Wallet into web applications.

#### .NET

- [dotnet-algorand-sdk](https://github.com/RileyGe/dotnet-algorand-sdk) - Community Algorand .NET SDK.
- [dotnet-algorand-sdk (FrankSzendzielarz)](https://github.com/FrankSzendzielarz/dotnet-algorand-sdk) - Maintained Algorand .NET SDK fork with AVM updates.
- [unity-algorand-sdk](https://github.com/CareBoo/unity-algorand-sdk) - Algorand SDK for Unity games.

#### Python

- [py-algorand-sdk](https://github.com/algorand/py-algorand-sdk) - Official Algorand Python SDK.
- [tinyman-py-sdk](https://github.com/tinymanorg/tinyman-py-sdk) - Official Tinyman AMM Python SDK.

#### Rust

- [rust-algorand-sdk](https://github.com/manuelmauro/algonaut) - Community Rust SDK for Algorand.

#### Swift

- [swift-algokit](https://github.com/CorvidLabs/swift-algokit) - AlgoKit utilities for Swift developers.
- [swift-algorand](https://github.com/CorvidLabs/swift-algorand) - Modern Swift SDK for Algorand with async/await and Swift concurrency.
- [swift-algorand-sdk](https://github.com/Jesulonimi21/Swift-Algorand-Sdk) - Community Swift SDK for interacting with Algorand.
- [swift-arc](https://github.com/CorvidLabs/swift-arc) - Swift library for Algorand ARC metadata standards.
- [swift-mint](https://github.com/CorvidLabs/swift-mint) - Swift library for minting ASAs and NFTs on Algorand.

### Testing & Debugging

- [algojig](https://github.com/Hipo/algojig) - Testing toolkit for Algorand smart contracts.
- [algokit-avm-debugger](https://github.com/algorandfoundation/algokit-avm-debugger) - Standalone AVM Debug Adapter Protocol implementation for contract debugging.
- [algorand-sdk-testing](https://github.com/algorand/algorand-sdk-testing) - Official cross-language testing framework for Algorand SDKs.
- [graviton](https://github.com/algorand/graviton) - Blackbox testing and property verification toolkit for TEAL programs.
- [irulan](https://irulan.dev/) - Open-source web app for deploying and testing Algorand smart contracts ([source](https://github.com/thencc/irulan)).
- [messagepack-debugger](https://github.com/algorand/messagepack-debugger) - Tool for visually comparing MessagePack objects during Algorand debugging.
- [swift-algotest](https://github.com/CorvidLabs/swift-algotest) - Swift testing framework for Algorand smart contracts with mock chain support.
- [tealer](https://github.com/crytic/tealer) - Static TEAL analyzer by Trail of Bits with automated vulnerability detectors.

### IDEs & CLI

- [algoDEA](https://algodea-docs.bloxbean.com/) - Algorand plugin for IntelliJ IDEA.
- [Algorand Visual Studio Extension](https://github.com/FrankSzendzielarz/AlgorandVisualStudio) - Visual Studio extension for C# and Algorand smart contract development.
- [AlgoRun](https://github.com/algorandfoundation/algorun) - Simple CLI utility for setting up and running an Algorand MainNet participation node.

### Deployment & Environment

- [Algorand Sandbox](https://github.com/algorand/sandbox) - Docker-based local Algorand development environment.
- [Official Algod Container](https://hub.docker.com/r/algorand/algod) - Official Algorand node Docker image.
- [Official Conduit Container](https://hub.docker.com/r/algorand/conduit) - Official Conduit data pipeline Docker image.

## Wallets & Asset Interaction

### Wallet Providers

> Non-exhaustive list of Algorand wallets. Listing is not an endorsement; always verify security practices independently.

- [A-Wallet](https://a-wallet.net/) - Open-source, HTML-only, self-custodial Algorand wallet.
- [Defly Wallet](https://defly.app/) - Algorand mobile wallet with integrated DeFi swaps and portfolio tools.
- [Exodus](https://www.exodus.com/) - Multi-chain wallet with Algorand support.
- [Gem Wallet](https://gemwallet.com/) - Open-source, self-custodial multi-chain mobile wallet with Algorand support.
- [Kibisis](https://github.com/kibis-is/web-extension) - Open-source Algorand browser extension wallet built with React and TypeScript.
- [Liquid Auth](https://github.com/algorandfoundation/liquid-auth) - Self-hosted passkey-to-keypair authentication and P2P signaling service ([JS client](https://github.com/algorandfoundation/liquid-auth-js)).
- [Pera Wallet](https://github.com/perawallet) - Open-source, community-driven Algorand wallet for mobile and web with post-quantum account support.

### Wallet Development

- [rsagg](https://github.com/dragmz/rsagg) - Rust library for GPU-accelerated Algorand vanity address generation.
- [use-wallet](https://github.com/txnlab/use-wallet) - Multi-framework wallet integration library for Algorand web applications by TxnLab.
- [wallet-provider](https://github.com/algorandfoundation/wallet-provider) - Official Algorand Foundation wallet provider libraries.

### Blockchain Explorers

- [Algo Explorer](https://github.com/corvid-agent/algo-explorer) - Open-source Algorand explorer with real-time transaction monitoring.
- [Algorand Ballet](https://alexisrondeau.me/algorand-ballet/) - 2D visual graph explorer for Algorand accounts.
- [Algorand Multiverse](https://algo3d.live/) - 3D visual graph explorer for Algorand accounts.
- [AlgoSurf](https://algo.surf/) - Fast Algorand network explorer with LocalNet support.
- [Allo](https://allo.info) - Unified Algorand explorer across MainNet, TestNet, and BetaNet by Nodely.
- [Pera Explorer](https://explorer.perawallet.app/) - Algorand account and ASA explorer by Pera Wallet.

### Portfolio Trackers

- [ASA Stats](https://www.asastats.com/) - Portfolio tracker summarizing Algorand asset valuations across wallet addresses.

### Name Services

- [NFDomains](https://app.nf.domains/) - Algorand name service and marketplace for human-readable Non-Fungible Domains (NFDs).

## Infrastructure & Ecosystem Services

### Nodes & Consensus Participation

- [nodekit](https://github.com/algorandfoundation/nodekit) - Official Terminal UI for installing, upgrading, and managing Algorand participation nodes.
- [Nodely](https://nodely.io) - Free Algorand Node/Indexer APIs, node operation guides, and daily snapshots.
- [reti](https://github.com/algorandfoundation/reti) - Contracts, node daemon, and UI for decentralized consensus staking pools on Algorand.
- [SubQuery](https://subquery.network) - Open, decentralized cross-chain data indexer supporting Algorand ([quickstart](https://academy.subquery.network/quickstart/quickstart_chains/algorand.html)).

### Blockchain Bridges

- [Algomint](https://app.algomint.io/) - Bridge bringing BTC and ETH liquidity to Algorand.
- [Messina](https://messina.one/) - Two-way bridge connecting Ethereum ERC-20 tokens and Algorand.

### Oracles

- [Gora](https://goranetwork.github.io/doc/) - Decentralized oracle network connecting Algorand smart contracts to off-chain data.

### Metrics and Analytics Services

- [Algorand MainNet Metrics](https://algorand.co/network-metrics) - Official live dashboard tracking Algorand scale, security, decentralization, and adoption.
- [Allo Metrics](https://allo.info/metrics) - Real-time Algorand MainNet statistics and consensus telemetry.
- [OnchainPulse ASA Safety Scanner](https://onchainpulse.theaslangroupllc.com) - Automated ASA token-safety scanner returning CLEAR/CAUTION/AVOID verdicts per call via x402 in Algorand USDC.
- [OpenChainBench](https://openchainbench.com) - Independent MIT-licensed RPC latency and L1 finality benchmarks comparing Algorand against 20+ chains.

## SSI, DID and Verifiable Credentials

- [did-algo](https://github.com/algorandfoundation/did-algo) - Official `did:algo` Decentralized Identifier method specification and tooling.
- [GoPlausible](https://goplausible.com) - Provides the [PLAUSIBLE protocol](https://github.com/GoPlausible) for W3C DIDs and Verifiable Credentials on Algorand, plus [ThisDID](https://thisdid.com) universal resolver.
- [Rocca](https://github.com/algorandfoundation/Rocca) - Algorand Foundation digital identity and verifiable credentials platform ([mobile wallet](https://github.com/algorandfoundation/rocca-wallet)).

## Application Platforms & Ecosystem

### DeFi Platforms

> Overview of active DeFi protocols on Algorand. Informational only; do your own research before using any protocol.

- [Aramid Finance](https://www.aramid.finance/) - Decentralized cross-chain bridge and protocol connecting Algorand with EVM chains.
- [Cometa](https://cometa.farm/) - Decentralized liquidity-as-a-service and yield farming platform on Algorand.
- [Folks Finance](https://folks.finance/) - Leading decentralized capital markets and lending protocol on Algorand.
- [Folks Finance JS SDK](https://github.com/Folks-Finance/folks-finance-js-sdk) - Official Folks Finance Algorand Protocol SDK.
- [Folks Router](https://github.com/Folks-Finance/folks-router) - Swap aggregation and routing SDK on Algorand by Folks Finance.
- [Lofty](https://www.lofty.ai/) - Tokenized real estate marketplace built on Algorand.
- [Pact](https://www.pact.fi/) - Decentralized Automated Market Maker (AMM) built on Algorand.
- [Stabilitas](https://stabilitas.finance/) - Stablecoin infrastructure and digital asset platform on Algorand.
- [Tinyman](https://tinyman.org/) - Decentralized trading protocol and AMM on Algorand.
- [Vestige](https://vestige.fi/) - Algorand DeFi analytics, swap aggregator, and ASA launchpad.

### NFT Marketplaces

- [Flatter](https://www.flatternft.com/) - NFT art and collectible marketplace on Algorand.
- [NFT Gallery](https://github.com/corvid-agent/nft-gallery) - Open-source Algorand NFT gallery browser with ARC-standard support.

### Prediction Markets

- [Alpha Arcade](https://www.alphaarcade.com/) - Decentralized prediction market platform on Algorand.

### Governance & Voting

- [gGov](https://github.com/algorandfoundation/gGov) - Algorand General Governance 2026 framework and contracts.
- [nft_voting_tool](https://github.com/algorandfoundation/nft_voting_tool) - Official Algorand Foundation tool for immutable on-chain voting.
- [xGov Smart Contracts](https://github.com/algorandfoundation/xgov-beta-sc) - Official smart contracts powering Algorand xGov decentralized grant governance ([web UI](https://github.com/algorandfoundation/xgov-beta-web)).

### Subscription Management

- [Subtopia](https://subtopia.io/) - Decentralized subscription management platform for dApps and creators accepting ALGO and ASAs.

## Learning & Community Resources

### Workshops & Courses

- [Algorand Python Workshop](https://github.com/algorand-devrel/algorand-python-workshop) - Hands-on workshop for building smart contracts with Algorand Python and AlgoKit.
- [Algorand School](https://github.com/cusma/algorand-school) - Comprehensive slide deck covering Algorand protocol fundamentals.
- [Algorand TypeScript Workshop](https://github.com/algorand-devrel/algorand-typescript-workshop) - Hands-on workshop for building smart contracts with Algorand TypeScript and AlgoKit.
- [Foundations of Blockchains](https://www.youtube.com/watch?v=KNJGPI0fuFA&list=PLEGCF-WLh2RLOHv_xUGLqRts_9JxrckiA) - Columbia University video course by Prof. Tim Roughgarden on Blockchain protocol fundamentals.
- [Zero to Hero Blockchain Algorand](https://github.com/VKappaKV/Zero-To-Hero-blockchain-Algorand) - Curated community learning path for Algorand developers.

### Community Tools & Projects

- [algonoderewards](https://github.com/cryptomalgo/algonoderewards) - Track and visualize Algorand node consensus rewards using the Nodely API.
- [Algorand Mempool Visualizer](https://mempool.algorand.ing/) - Real-time visualization of transactions entering the Algorand mempool.
- [AlgoTables](https://algotables.github.io/) - Suite of everyday utility tools for Algorand ecosystem participants.
- [algovanity](https://algovanity.com/) - Algorand vanity address generator ([source](https://github.com/Ripe/algovanity)).
- [galvanity](https://github.com/shmutalov/galvanity) - Go-based Algorand vanity address generator.
- [lazylora](https://github.com/aorumbayev/lazylora) - Terminal UI for exploring the Algorand Blockchain.
- [PXke Algorand News](https://algorand.pxke.me/) - AI-run, human-supervised daily newspaper covering Algorand releases and ecosystem news.
- [QRCode Generator](https://github.com/emg110/algorand-qrcode) - Universal QR code generator for Algorand ARC-26 URIs.
- [staketaxcsv](https://github.com/hodgerpodger/staketaxcsv) - Open-source Python backend for [stake.tax](https://stake.tax) generating tax CSVs for Algorand.
- [STOI](https://stoi.org/) - Decentralized song ownership via microDAOs on Algorand.
- [TinyBar](https://github.com/aorumbayev/tinybar) - macOS menu bar app tracking ASA prices from Tinyman.
- [txnDuck](https://github.com/No-Cash-7970/txnDuck) - Interactive transaction building tool for Algorand.
- [wen-tools](https://github.com/LoafPickleWW/wen-tools) - Bulk ASA and NFT operations toolkit for Algorand.

## Standards

### Algorand Request for Comments

> Finalized and foundational ARCs. Browse all standards in the [ARCs repository](https://github.com/algorandfoundation/ARCs) or [ARC Portal](https://arc.algorand.foundation).

- [ARC-20](https://github.com/algorandfoundation/arc20) - Smart ASA reference implementation for programmable assets.
- [ARC-3](https://github.com/algorandfoundation/ARCs/blob/main/ARCs/arc-0003.md) - Algorand Standard Asset parameters conventions for fungible and non-fungible tokens.
- [ARC-32](https://github.com/algorandfoundation/ARCs/blob/main/ARCs/arc-0032.md) - Application Specification standard.
- [ARC-4](https://github.com/algorandfoundation/ARCs/blob/main/ARCs/arc-0004.md) - Application Binary Interface (ABI) specification for smart contracts.
- [ARC-56](https://github.com/algorandfoundation/ARCs/blob/main/ARCs/arc-0056.md) - Extended Application Specification standard used by AlgoKit typed clients.
- [ARC-62](https://github.com/algorandfoundation/arc62) - ASA Circulating Supply standard and reference implementation.
- [ARC-69](https://github.com/algorandfoundation/ARCs/blob/main/ARCs/arc-0069.md) - On-chain ASA metadata convention using transaction notes.
- [ARC-89](https://github.com/algorandfoundation/arc89) - ASA Metadata Registry standard and reference implementation.

## Archived

> Defunct, archived, deprecated, or unmaintained projects have been moved to [ARCHIVED.md](ARCHIVED.md) to keep the main list high-signal and current.

## Contributing

Contributions welcome! Read the [contribution guidelines](CONTRIBUTING.md) first.
