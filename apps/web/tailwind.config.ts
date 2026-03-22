import type { Config } from "tailwindcss";

const config: Config = {
  content: [
    "./app/**/*.{ts,tsx}",
    "./components/**/*.{ts,tsx}",
    "./lib/**/*.{ts,tsx}",
    "../../packages/ui/src/**/*.{ts,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        canvas: "#07121f",
        ink: "#edf4ff",
        "ink-soft": "#a8b4cb",
        "line-soft": "rgba(255, 255, 255, 0.12)",
      },
      boxShadow: {
        glow: "0 32px 120px rgba(11, 96, 176, 0.28)",
      },
    },
  },
  plugins: [],
};

export default config;
