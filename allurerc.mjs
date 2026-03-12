import { defaultChartsConfig, defineConfig } from "allure";


export default defineConfig({
  name: "Allure 3 Report",
  output: "./allure-report",
  historyPath: "./history.jsonl",
  plugins: {
    awesomeAll: {
      import: "@allurereport/plugin-awesome",
      options: {
        reportName: "Allure 3 Report grouped by Feature",
        singleFile: false,
        reportLanguage: "en",
        open: true,
        groupBy: ["feature"],
      },
    },
    dashboard: {
    options: {
      singleFile: false,
      reportName: "Test run dashboard",
      reportLanguage: "en",
      layout: defaultChartsConfig,
    },
  },
  },
  variables: {
    env_variable: "unknown",
    build: process.env.RELEASE_INFO || "local",
  },
  environments: {},
});
