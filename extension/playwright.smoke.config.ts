import { defineConfig } from "@playwright/test";

// A stand-in until the smoke's configuration is written (#614): its test runs red first.
const config = defineConfig({});

export default config;
