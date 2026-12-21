# Homebrew Tap for DockFlip & TopSwitch

Official Homebrew Cask tap for [@Gotit-zhx](https://github.com/Gotit-zhx)’s native Swift macOS screen-edge utilities (**macOS 13+ · Apple Silicon & Intel · MIT Open Source · 100% Offline**).

## One-Line Install

No separate `brew tap` or `brew trust` step required — using the fully qualified cask name automatically taps this repository and authorizes only the cask you install (compatible with Homebrew 6+ Tap Trust).

### DockFlip — Click the active Dock icon to hide/minimize & right-click Mission Control previews to close

```bash
brew install --cask gotit-zhx/tap/dockflip
```

- Website: https://gotit-zhx.github.io/dock-flip/ · [中文](https://gotit-zhx.github.io/dock-flip/zh/)
- Repository: https://github.com/Gotit-zhx/dock-flip

### TopSwitch — Scroll anywhere on the macOS menu bar to switch Spaces & native `⌘Tab` apps

```bash
brew install --cask gotit-zhx/tap/topswitch
```

- Website: https://gotit-zhx.github.io/top-switch/ · [中文](https://gotit-zhx.github.io/top-switch/zh/)
- Repository: https://github.com/Gotit-zhx/top-switch

### Install Both Companion Apps Together

```bash
brew install --cask gotit-zhx/tap/dockflip gotit-zhx/tap/topswitch
```

## Upgrade & Uninstall

Quit the running app(s) before upgrading:

```bash
# Upgrade
brew upgrade --cask dockflip
brew upgrade --cask topswitch

# Uninstall (add --zap to also remove local preferences)
brew uninstall --cask dockflip
brew uninstall --cask topswitch
```

## Notes on Signing & Sync

- Both apps are free, open-source, self-signed macOS utilities (not Apple notarized). Verify releases against the `.sha256` digests published in each repository’s GitHub Releases and follow [Apple’s guide](https://support.apple.com/en-us/102445) under **System Settings → Privacy & Security** if prompted on first launch.
- Cask definitions in [`Casks/`](Casks/) are automatically synced from [`Gotit-zhx/dock-flip`](https://github.com/Gotit-zhx/dock-flip/blob/main/Casks/dockflip.rb) and [`Gotit-zhx/top-switch`](https://github.com/Gotit-zhx/top-switch/blob/main/Casks/topswitch.rb).
