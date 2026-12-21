import { defineConfig } from "vite";

export default defineConfig({
  base: "./",
  build: {
    rollupOptions: {
      input: {
        service: "index.html",
        legacySystemRedirect: "system.html",
        methodology: "methodology.html"
      }
    }
  }
});
