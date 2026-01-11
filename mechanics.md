<p align="center">
  <img src="dispenser.png" width="420" />
</p>

<h1 align="center">$Dispenser</h1>

<p align="center">
A mechanical token distribution primitive.
</p>

---

## Overview

$Dispenser is a distribution mechanism designed to convert ongoing system activity into proportional token flow back to holders.

It does not rely on staking, snapshots, lockups, claim windows, or yield assumptions.
Distributions are executed based solely on live balances at the moment a cycle runs.

Ownership is the only input.

---

## Motivation

Most token distribution systems introduce behavioral distortion through abstraction layers such as staking contracts, reward schedules, or snapshot games.

These systems separate ownership from eligibility.

$Dispenser removes this separation entirely.

If a wallet holds tokens at execution time, it participates.
If it does not, it does not.

---

## System Model

The system consists of three conceptual components:

1. Inflow
2. Accumulation
3. Distribution

Tokens flow into the Dispenser from predefined sources.
Tokens accumulate until a distribution cycle executes.
Tokens are distributed proportionally to holders based on live balances.

The system has no memory of past ownership.
It evaluates state only at execution time.

---

## Inflow Sources

Tokens may be routed into the Dispenser from any external system, including:

- Protocol fees
- Volume or trading bots
- External contracts
- Manual deposits

Once tokens enter the Dispenser, they lose origin context.
All tokens are treated uniformly.

---

## Distribution Cycles

Distributions occur during discrete execution cycles.

Cycles may be time-based, condition-based, or externally triggered depending on configuration.
At execution, the Dispenser performs the following steps:

1. Reads current holder balances
2. Applies eligibility rules
3. Calculates proportional allocations
4. Pushes tokens directly to wallets

There are no snapshots.
There are no claims.

---

## Eligibility Rules

Eligibility rules are enforced mechanically at execution time.

Examples include:
- Minimum balance thresholds
- Excluded contract addresses
- Restricted wallets

These rules are transparent and deterministic.

---

## Holder Allocation

Allocation is proportional to live ownership.

If a wallet holds 1 percent of circulating supply at execution, it receives approximately 1 percent of the distributable pool.

There are no bonuses.
There are no penalties.
There is no historical weighting.

---

## Behavioral Properties

The system aligns incentives naturally.

Sustained ownership results in sustained participation.
Short-term hopping provides no guaranteed advantage.
Reducing exposure immediately reduces allocation.

The token itself becomes the interface.

---

## What This Is Not

$Dispenser is not:
- A staking system
- A yield protocol
- A promise of return
- A price support mechanism

It is a mechanical redistribution layer.

---

## Full Mechanics Explanation

$Dispenser is a passive accumulation system. Tokens are routed into the contract from predefined sources such as protocol fees, trading bots, or external systems.

Tokens are not distributed immediately and instead remain pooled until a distribution cycle executes.

Distribution cycles are discrete execution events. At the moment execution occurs, the contract evaluates the current holder set. This evaluation is not historical and does not rely on snapshots.

Balances are read exactly as they exist at execution.

Every eligible wallet is measured proportionally relative to circulating supply. If a wallet holds more supply at execution, it receives more tokens. If it holds less, it receives less.

There is no claim function. Tokens are pushed directly to wallets as part of execution.

The system does not optimize outcomes. It simply converts inbound tokens into outbound distribution.

---

## Disclaimer

This software is experimental.
No guarantees are provided.
Use at your own risk.