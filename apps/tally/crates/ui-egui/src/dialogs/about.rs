use super::Dialog;

/// Help ▸ About Khanat: the app, its contributors and the AI models that helped. The credits
/// are compiled in (`crate::credits`, docs/contributors.md).
pub(super) fn about(ui: &mut egui::Ui, d: &mut Dialog) {
    ui.horizontal(|ui| {
        for tab in ["About", "Contributors", "Models"] {
            if ui.selectable_label(d.tab == tab, tab).clicked() {
                d.tab = tab.to_string();
            }
        }
    });
    ui.separator();
    match d.tab.as_str() {
        "Contributors" => crate::credits::contributors_ui(ui),
        "Models" => crate::credits::models_ui(ui),
        _ => {
            ui.heading(crate::PRODUCT_NAME);
            ui.label(crate::PRODUCT_NAME_AR);
            ui.label(format!("Version {}", env!("CARGO_PKG_VERSION")));
            ui.add_space(4.0);
            ui.label("A spreadsheet application in the White Office suite.");
            ui.hyperlink_to("whiteoffice.whitebearom.com/apps/tally", "https://whiteoffice.whitebearom.com/apps/tally.html");
        }
    }
}
