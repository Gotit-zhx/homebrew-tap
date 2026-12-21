# Homebrew Tap

Personal [Homebrew](https://brew.sh) tap for [@Gotit-zhx](https://github.com/Gotit-zhx)’s open-source macOS apps and tools.

## Install

No separate `brew tap` or `brew trust` step is required — installing with the full `gotit-zhx/tap/<name>` path taps this repository and authorizes only that package (compatible with Homebrew 6+ [Tap Trust](https://docs.brew.sh/Tap-Trust)):

```bash
# macOS apps (Casks)
brew install --cask gotit-zhx/tap/<cask>

# CLI tools (Formulae)
brew install gotit-zhx/tap/<formula>
```

Browse available packages in [`Casks/`](Casks/) (or `Formula/` when present), or list them from Terminal:

```bash
brew tap gotit-zhx/tap && brew tap-info gotit-zhx/tap
```

## Upgrade & Uninstall

```bash
# Upgrade
brew upgrade --cask <cask>     # or: brew upgrade <formula>

# Uninstall (add --zap for casks to also clear local preferences)
brew uninstall --cask <cask>   # or: brew uninstall <formula>
```

## Notes

- Casks in this tap may distribute free, self-signed open-source macOS builds without paid Apple notarization. Check each upstream repository’s release checksums and follow [Apple’s official guidance](https://support.apple.com/en-us/102445) if macOS prompts on first launch.
- Package definitions are synced automatically from their upstream repositories under [@Gotit-zhx](https://github.com/Gotit-zhx). Licensed under [MIT](LICENSE).
