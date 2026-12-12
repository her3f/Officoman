pub const DISPLAY_NAME: &str = "Masfufa";

pub fn display_name(locale: &str) -> &'static str {
    if locale == "ar" { "مصفوفة" } else { DISPLAY_NAME }
}
