export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      // You can add custom product colors here if needed
      colors: {
        glowboost: {
          light: '#fde68a',
          DEFAULT: '#f59e0b',
          dark: '#b45309',
        }
      }
    },
  },
  plugins: [],
}