# Known Limitations — v0.1.0 Beta

This Beta milestone exposes a hands-on Android REPL. The following constraints are expected when you first try it.

1. **Screenshot requires first-run authorization.** MediaProjection still needs an explicit on-device approval flow before screenshots work reliably.
2. **LAN only.** The desktop agent must be on the same Wi-Fi as the phone. This beta intentionally keeps the service on the phone and the traffic local, so there is no cloud relay or NAT traversal path yet.
3. **REPL-first product surface.** The public story is stepwise control and smoke flows; advanced multi-step template execution remains available through `/execute`, but there is not yet a polished public template UI.
4. **Beta permissions are still hands-on.** Accessibility and screenshot capabilities may still require manual confirmation on the phone.
5. **The Android app is downloaded from the website.** The official download is [aivane.net/download](https://aivane.net/download); [GitHub Releases](https://github.com/aivanelabs/ai-rpa/releases) attach the same APK for each repository release.

An optional server-side or relay path is being considered for a later phase, but the current beta should be understood as local-first and LAN-scoped.
