# Historical race playback

## Core scenario

A viewer selects a prepared historical race and several drivers, plays the race, then pauses to compare drivers at a single session timestamp. Each driver's source samples can arrive at different times. A comparison must refer to the same instant for every driver.

- Show races only after preparation completes. Import alone does not establish readiness. Ordinary viewers cannot start preparation.
- Represent each car by its estimated progress along a shared reference path. The path cannot establish the surveyed track centerline or individual racing lines.
- Keep reconstruction evidence separate from playback behavior. Compare migrated algorithms against matching research inputs and metrics before claiming equivalent results.

## Research boundary

The [publication summary](../../README.md) identifies the original study. Its reported 40.6% reduction in mean absolute error compared speed-assisted methods with linear interpolation for two-second synthetic gaps. The evaluation covered 1,414 synthetic gaps across two 2024 races. It did not establish a reliable mean-error advantage for RTS smoothing over Speed Bridge. Do not generalize those results to natural outages or unseen circuits without new measurements.

## Open decisions

Confirm race coverage, handling of unavailable telemetry, playback accuracy and latency targets, and the production reconstruction method during application design. Additional session types, UI framework, storage layout and hosting provider remain open. The management prototype illustrates possible interactions and does not establish delivery or acceptance.
