//! White Office ships a bundled catalog. Signed release data can never add an app.

use base64::{Engine, engine::general_purpose::STANDARD};
use ed25519_dalek::{Signature, VerifyingKey, pkcs8::DecodePublicKey};

use crate::catalog::{CraftApp, SUITE};

pub const CATALOG_URL: &str = "https://whiteoffice.whitebearom.com/launcher-catalog.toml";
pub const SIGNATURE_URL: &str = "https://whiteoffice.whitebearom.com/launcher-catalog.toml.sig";
const PUBLIC_KEY_PEM: &str = include_str!("../assets/launcher-catalog-public-key.pem");
pub const MAX_CATALOG_BYTES: usize = 1 << 20;
pub const MAX_SIGNATURE_BYTES: usize = 128;

pub fn apps() -> &'static [CraftApp] {
    &SUITE
}

pub(crate) fn pinned_key() -> Result<VerifyingKey, String> {
    VerifyingKey::from_public_key_pem(PUBLIC_KEY_PEM).map_err(|_| "invalid compiled catalog key".into())
}

/// Checks a base64 Ed25519 `signature` over the exact `bytes`, before anything parses them.
pub(crate) fn check_signature(bytes: &[u8], signature: &[u8], max_bytes: usize, key: &VerifyingKey) -> Result<(), String> {
    if bytes.len() > max_bytes || signature.len() > MAX_SIGNATURE_BYTES {
        return Err("signed file or signature exceeds its byte limit".into());
    }
    let encoded = std::str::from_utf8(signature).map_err(|_| "signature is not UTF-8")?.trim();
    let decoded = STANDARD.decode(encoded).map_err(|_| "invalid base64 signature")?;
    let signature = Signature::from_slice(&decoded).map_err(|_| "invalid Ed25519 signature length")?;
    key.verify_strict(bytes, &signature).map_err(|_| "signature does not match the pinned key".into())
}
