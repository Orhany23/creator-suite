// =====================================================================
//  OrhanLabs Creator Suite — Storefront Configuration
//  Hosted on GitHub Pages (main branch, .nojekyll).
//  Checkout & licensing: Polar.sh (Merchant of Record).
//  Windows portable .zip downloads: GitHub Releases.
// =====================================================================

window.STORE_CONFIG = {
  brandName: "OrhanLabs Creator Suite",
  supportEmail: "yasliorhan26@gmail.com",
  siteUrl: "https://orhany23.github.io/creator-suite/",
  releaseTag: "v1.0.0",

  versions: {
    clipvault: "v2.0",
    voxscribe: "v1.0",
    fluxconvert: "v1.0",
  },

  sizes: {
    clipvault: "34.8 MB",
    voxscribe: "117.7 MB",
    fluxconvert: "29.6 MB",
  },

  prices: {
    bundle: "$49",
    bundleStrike: "$77",
    bundleSave: "$28",
    clipvault: "$29",
    voxscribe: "$29",
    fluxconvert: "$19",
  },

  sha256: {
    clipvault: "35209d13b2d667632509e8d0d1957d64b039a28f848fb23a4e4f0a07f6ee9eeb",
    voxscribe: "cfbc034851c4110c13936b699c20b2b13d24fc167d94531e735ff3b74a4ab178",
    fluxconvert: "051efa01f38281404f167979e9cb250817ecf4583656c4b3014b3afe03c97134",
  },

  // Active checkout links (temporary: live Gumroad while Polar.sh human review completes)
  activeCheckout: "gumroad",
  checkoutUrls: {
    bundle49: "https://yasliorhan.gumroad.com/l/orhanlabs-bundle",
    clipvault29: "https://yasliorhan.gumroad.com/l/orhanlabs-clipvault",
    voxscribe29: "https://yasliorhan.gumroad.com/l/orhanlabs-voxscribe",
    fluxconvert19: "https://yasliorhan.gumroad.com/l/orhanlabs-fluxconvert",
  },

  // Direct Windows portable ZIP downloads hosted on GitHub Releases
  freeDownloadUrls: {
    clipvault: "https://github.com/Orhany23/creator-suite/releases/download/v1.0.0/ClipVault_Studio_Windows_v2.0.zip",
    voxscribe: "https://github.com/Orhany23/creator-suite/releases/download/v1.0.0/VoxScribe_AI_Windows_v1.0.zip",
    fluxconvert: "https://github.com/Orhany23/creator-suite/releases/download/v1.0.0/FluxConvert_Studio_Windows_v1.0.zip",
  },

  // Additional marketplace & package-manager channels
  marketplaceUrls: {
    gumroad: {
      bundle49: "https://yasliorhan.gumroad.com/l/orhanlabs-bundle",
      clipvault29: "https://yasliorhan.gumroad.com/l/orhanlabs-clipvault",
      voxscribe29: "https://yasliorhan.gumroad.com/l/orhanlabs-voxscribe",
      fluxconvert19: "https://yasliorhan.gumroad.com/l/orhanlabs-fluxconvert",
    },
    polar: {
      bundle49: "https://buy.polar.sh/polar_cl_XzWdMDnLZk0yxk1nWSndBBTXfjljnSnkc7jU10IcgY2",
      clipvault29: "https://buy.polar.sh/polar_cl_1RSwar4SMXZ9foLTsO7UgAmJTbLN9eZ9l6NqN3nCzWV",
      voxscribe29: "https://buy.polar.sh/polar_cl_NhRUyaINCJqGgiqVhHgXh0UPDNtg8UGe25S012694Cf",
      fluxconvert19: "https://buy.polar.sh/polar_cl_XvN7ka2uBgQ60dgoCzwcVSdrS6k13ALBGUk4v3w1O90",
    },
    itchIo: {
      clipvault29: "https://orhany23.itch.io/clipvault-studio-smart-media-clipping-editor-ready-h264-mp4-studio",
      voxscribe29: "https://orhany23.itch.io/voxscribe-ai-offline-ai-subtitles-transcription-studio",
      fluxconvert19: "https://orhany23.itch.io/fluxconvert-studio-offline-video-916-reels-heic-pdf-converter",
    },
    paddle: {},
    microsoftStore: {},
    chromeWebStore: "",
    edgeAddons: "",
    scoopBucket: "https://github.com/Orhany23/creator-suite",
  },
};
