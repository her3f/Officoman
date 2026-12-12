//! The compiled channel, shared by the About dialog and the window name. The build script sets
//! `cfg(podium_nightly_v1)` and `PODIUM_BUILT_VERSION` from `PODIUM_BUILD_CHANNEL`, the
//! same switch the app crate's build script reads, so both crates agree in one build.

/// The display name used by the Launcher and the operating system.
pub const fn app_name() -> &'static str {
    use crate::os_window::{LaunchIdentity, name_for};
    name_for(if is_nightly() { LaunchIdentity::NightlyV1 } else { LaunchIdentity::Stable })
}

pub(crate) const ARABIC_APP_NAME: &str = "مِنبر";

/// Draw the Arabic name when a build has Arabic UI glyphs available.
pub(crate) fn arabic_app_name(ctx: &egui::Context) -> Option<&'static str> {
    ctx.fonts_mut(|fonts| fonts.has_glyphs(&egui::FontId::proportional(13.0), ARABIC_APP_NAME)).then_some(ARABIC_APP_NAME)
}

pub const fn is_nightly() -> bool {
    cfg!(podium_nightly_v1)
}

/// The version the binary was built as: the workspace version for stable, the prepared Nightly
/// feed identity for Nightly (never the bare Cargo version).
pub const fn version() -> &'static str {
    env!("PODIUM_BUILT_VERSION")
}

#[cfg(test)]
mod tests {
    #[test]
    fn nightly_and_stable_names_match_the_build_channel() {
        assert_eq!(super::is_nightly(), cfg!(podium_nightly_v1));
        assert_eq!(super::app_name(), if cfg!(podium_nightly_v1) { "Minbar Nightly" } else { "Minbar" });
        assert!(super::version().starts_with(env!("CARGO_PKG_VERSION").split('-').next().unwrap_or_default()));
    }

    #[test]
    fn a_nightly_build_never_reports_the_bare_workspace_version() {
        if cfg!(podium_nightly_v1) {
            assert_ne!(super::version(), env!("CARGO_PKG_VERSION"));
            assert!(super::version().contains("-nightly."));
        }
    }
}
