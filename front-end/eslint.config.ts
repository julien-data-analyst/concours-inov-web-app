import js from "@eslint/js";
import globals from "globals";
import tseslint from "typescript-eslint";
import pluginVue from "eslint-plugin-vue";
import { defineConfig } from "eslint/config";

export default defineConfig([
  {
    files: ["**/*.{js,mjs,cjs,ts,mts,cts,vue}"],
    plugins: { js },
    extends: ["js/recommended"],
    languageOptions: {
      globals: {
        ...globals.browser,
        // Vue core (auto-imported by Nuxt)
        ref: "readonly",
        computed: "readonly",
        reactive: "readonly",
        watch: "readonly",
        watchEffect: "readonly",
        onMounted: "readonly",
        onUnmounted: "readonly",
        nextTick: "readonly",
        // Nuxt composables (auto-imported)
        useState: "readonly",
        useRoute: "readonly",
        useRouter: "readonly",
        navigateTo: "readonly",
        definePageMeta: "readonly",
        useRuntimeConfig: "readonly",
        $fetch: "readonly",
        // Project composables (auto-imported by Nuxt from composables/)
        useAuth: "readonly",
        useToken: "readonly",
        useApi: "readonly",
        useOAuth: "readonly",
        useHouseholds: "readonly",
        useFormValidation: "readonly",
        useNotifBubbles: "readonly",
        // Zod schemas (auto-imported from composables/ or utils/)
        loginSchema: "readonly",
        registerSchema: "readonly",
        // Types used globally
        StorageStats: "readonly",
      },
    },
  },
  tseslint.configs.recommended,
  pluginVue.configs["flat/essential"],
  {
    files: ["**/*.vue"],
    languageOptions: { parserOptions: { parser: tseslint.parser } },
    rules: {
      "vue/multi-word-component-names": "off",
    },
  },
  {
    rules: {
      "@typescript-eslint/no-unused-vars": ["error", {
        varsIgnorePattern: "^_",
        argsIgnorePattern: "^_",
        caughtErrorsIgnorePattern: "^_",
      }],
    },
  },
]);