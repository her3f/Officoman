//! The Craft App Suite: bundled data with a signed hosted startup snapshot.
//!
//! The list is data so a later version can fetch it from an API; [`SUITE`] is the built-in copy.
//!
//! Text here is English, the source the UI translates from: each `tagline` has a catalog row
//! keyed by the app id (`tr_ctx(app.id, app.tagline)` in `ui-egui`).

/// Who makes an app. Official apps live under [`GITHUB_OWNER`]; a community app is maintained
/// outside White Office and is labelled as such wherever it is shown.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum AppKind {
    Official,
    Community,
}

/// One app in the suite.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub struct CraftApp {
    /// Machine name: repo, binary, package and asset stem (`photocraft`).
    pub id: &'static str,
    /// Display name (`PhotoCraft`).
    pub name: &'static str,
    /// Arabic spelling of the product name, when supplied.
    pub arabic_name: Option<&'static str>,
    /// What it's for, in a few words (English; the UI translates it by app id).
    pub tagline: &'static str,
    /// Brand colour (sRGB), for surfaces: whiteoffice.whitebearom.com's `--app`.
    pub color: [u8; 3],
    /// The brand colour for text on a light background (the site's light `--app-ink`).
    pub ink_light: [u8; 3],
    /// The brand colour for text on a dark background (the site's dark `--app-ink`).
    pub ink_dark: [u8; 3],
    /// GitHub `owner/repo`.
    pub repo: &'static str,
    /// The repo's `owner/repo` before its owner was renamed, asked whenever `repo` has no release, so
    /// the launcher works on either side of the rename (MailCraft: `UCS-Care-Group` became `UCSLabs`).
    // lean: one former name; drop it once the old name stops redirecting (her3f/officoman#1593).
    pub former_repo: Option<&'static str>,
    /// Older names its release assets may carry (`Sheaf` shipped as `PrintCraft` until 0.2.1).
    pub former_ids: &'static [&'static str],
    /// Older display names its installers registered (`Sheaf`'s MSI said `PrintCraft` until 0.2.1).
    pub former_names: &'static [&'static str],
    /// The `.app` bundle stem on macOS when it differs from `name` (`White Office` for `White Office Studio`).
    pub mac_bundle_name: Option<&'static str>,
    pub kind: AppKind,
    /// Who publishes it, as the card's byline shows it (`White Office`, `Tangency Labs`).
    pub publisher: &'static str,
    /// The publisher its Windows installer names, when it isn't White Office's (`White Office`).
    pub msi_publisher: Option<&'static str>,
    /// Existing Windows installation directory when it differs from the display name.
    pub msi_folder_name: Option<&'static str>,
    /// The bundle id when it isn't `io.github.her3f.<id>` (a community app brings its own).
    pub bundle: Option<&'static str>,
    /// Older bundle ids its Flatpak shipped under (`SolidCraft` was `io.github.her3f.solidcraft`).
    pub former_bundles: &'static [&'static str],
    /// Its website, when it isn't a page on whiteoffice.whitebearom.com (a community app has its own).
    pub site: Option<&'static str>,
    /// The Apple Developer team whose Developer ID signature its macOS build must carry. `None`
    /// while those builds carry no signature the launcher can check: it then opens a copy that's
    /// there and links to the releases, but installs nothing.
    pub mac_team: Option<&'static str>,
}

/// Whether an app's ordinary version selection must leave Nightly copies to their own channel.
/// This is a product roster, independent of host adapter availability or signing configuration.
#[cfg(test)]
const SEPARATE_NIGHTLY_CHANNELS: &[(&str, &str)] = &[
    ("photocraft", "storytold/photocraft"),
    ("anicraft", "storytold/anicraft"),
    ("cadcraft", "storytold/cadcraft"),
    ("podium", "her3f/officoman"),
    ("designcraft", "storytold/designcraft"),
    ("effectcraft", "storytold/effectcraft"),
    ("figcraft", "storytold/figcraft"),
    ("filmcraft", "storytold/filmcraft"),
    ("tally", "her3f/officoman"),
    ("lightcraft", "storytold/lightcraft"),
    ("materialcraft", "storytold/materialcraft"),
    ("soundcraft", "storytold/soundcraft"),
    ("texturecraft", "storytold/texturecraft"),
    ("vectorcraft", "storytold/vectorcraft"),
    ("nib", "her3f/officoman"),
];

impl CraftApp {
    /// This app has a separate Nightly destination on every host, even where installation refuses.
    pub fn has_separate_nightly_channel(&self) -> bool {
        #[cfg(test)]
        { return self.kind == AppKind::Official && SEPARATE_NIGHTLY_CHANNELS.iter().any(|(app, repository)| self.id == *app && self.repo == *repository); }
        #[cfg(not(test))]
        { false }
    }

    /// `io.github.her3f.<id>`: macOS bundle id, Flatpak id and Linux desktop-file id.
    pub fn bundle_id(&self) -> String {
        self.bundle.map_or_else(|| format!("io.github.her3f.{}", self.id), str::to_string)
    }

    pub fn releases_url(&self) -> String {
        format!("https://github.com/{}/releases", self.repo)
    }

    pub fn repo_url(&self) -> String {
        format!("https://github.com/{}", self.repo)
    }

    /// The app's website: its page on whiteoffice.whitebearom.com, or a community app's own site.
    pub fn website(&self) -> String {
        self.site.map_or_else(|| format!("https://whiteoffice.whitebearom.com/apps/{}", self.id), str::to_string)
    }

    /// Whether the launcher installs this app from a `kind` package.
    pub fn installs(&self, kind: crate::PackageKind) -> bool {
        kind != crate::PackageKind::Dmg || self.mac_team.is_some()
    }

    /// Whether this app runs on the given operating system.
    pub fn runs_on(&self, os: crate::Os) -> bool {
        match os {
            crate::Os::FreeBsd => self.id != "whiteoffice",
            _ => true,
        }
    }

    /// Bundle ids this app may be installed under, current first.
    pub fn bundle_ids(&self) -> impl Iterator<Item = String> + '_ {
        std::iter::once(self.bundle_id()).chain(self.former_bundles.iter().map(ToString::to_string))
    }

    /// Asset stems this app's releases may use, current first.
    pub fn stems(&self) -> impl Iterator<Item = &'static str> + '_ {
        std::iter::once(self.id).chain(self.former_ids.iter().copied())
    }

    /// Display names this app's installers may have registered, current first.
    pub fn names(&self) -> impl Iterator<Item = &'static str> + '_ {
        std::iter::once(self.name).chain(self.former_names.iter().copied())
    }

    pub fn msi_folder_name(&self) -> &'static str {
        self.msi_folder_name.unwrap_or(self.name)
    }

    /// The primary `.app` bundle stem on macOS (`White Office` or `PhotoCraft`).
    pub fn mac_bundle_name(&self) -> &'static str {
        self.mac_bundle_name.unwrap_or(self.name)
    }

    /// Bundle stems a macOS `.app` may carry (`White Office` and `White Office Studio`), release name first.
    pub fn mac_bundle_names(&self) -> impl Iterator<Item = &'static str> + '_ {
        let primary = self.mac_bundle_name();
        std::iter::once(primary)
            .chain(std::iter::once(self.name).filter(move |&n| n != primary))
            .chain(self.former_names.iter().copied().filter(move |&n| n != primary && n != self.name))
    }

    pub fn by_id(id: &str) -> Option<&'static CraftApp> {
        crate::hosted_catalog::apps().iter().find(|a| a.id == id)
    }
}

const fn app(
    id: &'static str,
    name: &'static str,
    tagline: &'static str,
    [color, ink_light, ink_dark]: [[u8; 3]; 3],
    repo: &'static str,
) -> CraftApp {
    CraftApp {
        id,
        name,
        arabic_name: None,
        tagline,
        color,
        ink_light,
        ink_dark,
        repo,
        former_repo: None,
        former_ids: &[],
        former_names: &[],
        mac_bundle_name: None,
        kind: AppKind::Official,
        publisher: "White Office",
        msi_publisher: Some("White Office"),
        msi_folder_name: None,
        bundle: None,
        former_bundles: &[],
        site: None,
        // These builds are not code-signed, so macOS installs are not offered.
        mac_team: None,
    }
}

// The bundled suite, in website display order, then the approved community apps.
include!(concat!(env!("OUT_DIR"), "/catalog.rs"));

/// The Apple Developer team that signs every official Craft App and White Office Launcher (Learning
/// Machines LLC): the macOS side of the Windows publisher check.
pub const WHITEOFFICE_TEAM_ID: &str = "DJ6XS33FX8";

/// White Office's website.
pub const WEBSITE_URL: &str = "https://whiteoffice.whitebearom.com";
/// The GitHub account every official Craft App's repository lives under. The release feed can
/// only move an app within it; a community app installs from its own repo, pinned in [`SUITE`].
pub const GITHUB_OWNER: &str = "her3f";
/// White Office on GitHub: every Craft App's source.
pub const GITHUB_URL: &str = "https://github.com/her3f/officoman";
/// White Office's social accounts: (service, URL). Shown as small icons, less prominent than Discord.
pub const SOCIAL: [(&str, &str); 0] = [];

/// The White Office community on Discord.
pub const DISCORD_URL: &str = "https://github.com/her3f/officoman/discussions";
/// Deep link into the Discord application for the White Office server invite.
pub const DISCORD_APP_URL: &str = "discord://-/invite/whiteoffice";

/// White Office Launcher itself, described like a Craft App so it can update itself with the same
/// machinery (asset names `whiteoffice-launcher-<ver>-…`, bundle id `io.github.her3f.whiteoffice-launcher`,
/// `White Office Launcher.app`). Not part of [`SUITE`].
pub const LAUNCHER: CraftApp = app(
    "whiteoffice-launcher",
    "White Office Launcher",
    "Installs and updates the White Office apps",
    [[0x0b, 0x0b, 0x0c], [0x0b, 0x0b, 0x0c], [0xf2, 0xf1, 0xee]],
    "her3f/officoman",
);

/// The launcher's own repo, checked so it can say when a newer launcher is out.
pub const LAUNCHER_REPO: &str = "her3f/officoman";
/// The launcher's own asset stem.
pub const LAUNCHER_ID: &str = "whiteoffice-launcher";

/// A White Office app's bundled 128 px PNG icon:
/// the UI draws it, and the Linux install puts it in the desktop menu.
pub fn app_icon_png(id: &str) -> Option<&'static [u8]> {
    Some(match id {
        "nib" => include_bytes!("../../../assets/app-icons/nib.png"),
        "tally" => include_bytes!("../../../assets/app-icons/tally.png"),
        "podium" => include_bytes!("../../../assets/app-icons/podium.png"),
        "sheaf" => include_bytes!("../../../assets/app-icons/sheaf.png"),
        "courier" => include_bytes!("../../../assets/app-icons/courier.png"),
        _ => return None,
    })
}


#[cfg(test)]
pub(crate) mod test_fixtures {
    use super::*;

    const PHOTO: CraftApp = fixture("photocraft", "PhotoCraft", "storytold/photocraft");
    const SOUND: CraftApp = fixture("soundcraft", "SoundCraft", "storytold/soundcraft");
    const FILM: CraftApp = fixture("filmcraft", "FilmCraft", "storytold/filmcraft");
    const VECTOR: CraftApp = fixture("vectorcraft", "VectorCraft", "storytold/vectorcraft");
    const MAIL: CraftApp = CraftApp {
        kind: AppKind::Community,
        ..fixture("mailcraft", "MailCraft", "UCS-Care-Group/mailcraft")
    };

    const fn fixture(id: &'static str, name: &'static str, repo: &'static str) -> CraftApp {
        app(id, name, "", [[0, 0, 0]; 3], repo)
    }

    pub(crate) fn test_app(id: &str) -> &'static CraftApp {
        match id {
            "photocraft" => &PHOTO,
            "soundcraft" => &SOUND,
            "filmcraft" => &FILM,
            "vectorcraft" => &VECTOR,
            "mailcraft" => &MAIL,
            _ => CraftApp::by_id(id).expect("test fixture or White Office app"),
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn every_app_has_its_icon() {
        for app in &SUITE {
            let png = app_icon_png(app.id).unwrap_or_else(|| panic!("no icon for {}", app.id));
            assert!(png.starts_with(b"\x89PNG\r\n\x1a\n"), "{} icon isn't a PNG", app.id);
        }
        assert!(app_icon_png("notacraft").is_none());
    }

    #[test]
    fn suite_contains_the_five_white_office_apps() {
        let expected = [
            ("nib", "Tansiq", Some("تنسيق"), "Nib"),
            ("tally", "Khanat", Some("خانات"), "Tally"),
            ("podium", "Minbar", Some("مِنبر"), "Podium"),
            ("sheaf", "Masfufa", Some("مصفوفة"), "Sheaf"),
            ("courier", "Barid", Some("بريد"), "Courier"),
        ];
        assert_eq!(SUITE.len(), expected.len());
        for (app, (id, display_name, arabic_name, folder_name)) in SUITE.into_iter().zip(expected) {
            assert_eq!((app.id, app.name, app.arabic_name), (id, display_name, arabic_name));
            assert_eq!(app.msi_folder_name(), folder_name);
            assert_eq!(app.mac_bundle_name(), folder_name);
            assert!(app.names().any(|name| name == folder_name));
            assert_eq!(app.stems().collect::<Vec<_>>(), [id]);
            assert_eq!(app.repo, LAUNCHER_REPO);
            assert_eq!(app.kind, AppKind::Official);
            assert_eq!(app.bundle_id(), format!("io.github.her3f.{}", app.id));
            assert_eq!(app.website(), format!("{WEBSITE_URL}/apps/{}.html", app.id));
            assert_eq!(app.mac_team, None);
        }
    }

    /// Apps can specify custom macOS bundle names and platform support.
    #[test]
    fn mac_bundle_names_and_platform_support() {
        let document = CraftApp::by_id("nib").unwrap();
        assert_eq!(document.mac_bundle_name(), "Nib");
        assert_eq!(document.mac_bundle_names().collect::<Vec<_>>(), ["Nib", "Tansiq"]);
        assert!(document.runs_on(crate::Os::FreeBsd));
        assert!(document.runs_on(crate::Os::Linux));
        assert!(document.runs_on(crate::Os::MacOs));
        assert!(document.runs_on(crate::Os::Windows));

        let custom = CraftApp {
            former_names: &["White Office"],
            mac_bundle_name: Some("White Office"),
            ..app(
                "whiteoffice",
                "White Office Studio",
                "AI image and video creation",
                [[47, 123, 245], [26, 91, 196], [127, 176, 255]],
                "storytold/whiteoffice",
            )
        };
        assert_eq!(custom.mac_bundle_name(), "White Office");
        assert_eq!(custom.mac_bundle_names().collect::<Vec<_>>(), ["White Office", "White Office Studio"]);
        assert!(!custom.runs_on(crate::Os::FreeBsd));
        assert!(custom.runs_on(crate::Os::Linux));
        assert!(custom.runs_on(crate::Os::MacOs));
        assert!(custom.runs_on(crate::Os::Windows));
    }
}
