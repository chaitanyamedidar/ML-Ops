/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    "./src/**/*.{js,jsx,ts,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        burnt_sienna: {
          DEFAULT: '#dd6e42',
          100: '#311409',
          200: '#612811',
          300: '#923c1a',
          400: '#c25022',
          500: '#dd6e42',
          600: '#e48a66',
          700: '#eba78d',
          800: '#f2c5b3',
          900: '#f8e2d9'
        },
        dutch_white: {
          DEFAULT: '#e8dab2',
          100: '#3f3313',
          200: '#7e6626',
          300: '#bc9938',
          400: '#d5ba72',
          500: '#e8dab2',
          600: '#ece0c0',
          700: '#f1e8d0',
          800: '#f6f0e0',
          900: '#faf7ef'
        },
        columbia_blue: {
          DEFAULT: '#c0d6df',
          100: '#1c2f37',
          200: '#375e6e',
          300: '#538ea5',
          400: '#88b2c3',
          500: '#c0d6df',
          600: '#cbdee5',
          700: '#d8e6ec',
          800: '#e5eef2',
          900: '#f2f7f9'
        },
        oxford_blue: {
          DEFAULT: '#03254e',
          100: '#010710',
          200: '#010f1f',
          300: '#02162f',
          400: '#021e3f',
          500: '#03254e',
          600: '#064ca1',
          700: '#0973f4',
          800: '#5aa1f9',
          900: '#acd0fc'
        }
      },
      backgroundImage: {
        'gradient-main': 'linear-gradient(135deg, #03254e 0%, #dd6e42 100%)',
        'gradient-btn': 'linear-gradient(135deg, #03254e 0%, #dd6e42 100%)',
        'gradient-price': 'linear-gradient(135deg, #03254e 0%, #dd6e42 100%)',
      }
    },
  },
  plugins: [],
}
