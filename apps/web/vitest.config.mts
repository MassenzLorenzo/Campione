import { fileURLToPath } from "node:url";
import { defineConfig } from "vitest/config";

const alias = { "@": fileURLToPath(new URL(".", import.meta.url)) };
const exclude = ["node_modules/**", ".next/**"];

export default defineConfig({
  resolve: { alias },
  test: {
    projects: [
      {
        // Funzioni pure in lib/: ambiente node, nessun DOM.
        resolve: { alias },
        test: { name: "lib", include: ["**/*.test.ts"], exclude, environment: "node" },
      },
      {
        // Componenti React con stato o effetti (ADR 0008): DOM simulato con jsdom.
        resolve: { alias },
        test: { name: "componenti", include: ["**/*.test.tsx"], exclude, environment: "jsdom" },
      },
    ],
  },
});
