/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    './app/**/*.{js,ts,jsx,tsx,mdx}',
    './app/components/**/*.{js,ts,jsx,tsx,mdx}',
    './components/**/*.{js,ts,jsx,tsx,mdx}',
  ],
  theme: {
    extend: {
      colors: {
        'cgi-red': '#E31937',
        'cgi-red-hover': '#C41230',
        'bg-app': '#090D16',
        'bg-surface': '#0F172A',
        'bg-card': '#1E293B',
      },
    },
  },
  plugins: [],
}
