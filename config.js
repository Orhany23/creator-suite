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
  releaseTag: "v1.1.0",

  versions: {
    clipvault: "v2.1",
    voxscribe: "v1.1",
    fluxconvert: "v1.1",
  },

  sizes: {
    clipvault: "37.4 MB",
    voxscribe: "122.5 MB",
    fluxconvert: "32.1 MB",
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
    clipvault: "49c9767a3ca0f1954dc07d4a057b254c21053ddff50f641800703d06e431dc10",
    voxscribe: "79cb55d81baccb899ad5612510c0cebb10fa00abe4b8cb31001af092f97feabd",
    fluxconvert: "4a35b7963c208ace5e10909272689f51140dc68f31788751edb9b036945de4dc",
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
    clipvault: "https://github.com/Orhany23/creator-suite/releases/download/v1.1.0/ClipVault_Studio_Windows_v2.1.zip",
    voxscribe: "https://github.com/Orhany23/creator-suite/releases/download/v1.1.0/VoxScribe_AI_Windows_v1.1.zip",
    fluxconvert: "https://github.com/Orhany23/creator-suite/releases/download/v1.1.0/FluxConvert_Studio_Windows_v1.1.zip",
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
