"""The drawings of the tract design "Falling code" (tools/tracts.py, and its QR code in tools/tract_codes.py): green letters coming down a dark screen, and
pictures in green light: a red pill and a blue one, a hallway of doors with one lit, a telephone off its hook, a city, rings in the air, and an open
door. Our own drawings, with nothing taken from any film. The letters are Hebrew and Greek by turns, so that no words come of them."""
import math, random
from tract_creatures import P, f, limb, put
BLACK, DARK, DIM, MID, GREEN, PALE, WHITE = '#010603', '#04150b', '#0c5a2c', '#17a24d', '#35f07c', '#b8ffd0', '#f2fff6'
HEB = 22
LETTERS = [  # Hebrew, then Greek, about 85 high round 0,0; outlines from the Noto Sans fonts (SIL Open Font License)
    'M19 36Q14 27 9 19Q4 11 -2 3Q-7 -4 -13 -11Q-15 -15 -18 -18Q-21 -22 -24 -25Q-26 -28 -29 -31Q-31 -34 -32 -36H-16Q-14 -33 -11 -29Q-9 -26 -6 -22Q-3 -18 0 -14Q6 -7 12 1Q17 10 23 18Q29 27 35 36ZM-35 36 -32 16Q-31 9 -29 4Q-27 -2 -22 -7Q-18 -11 -11 -14L-7 -5Q-11 -3 -13 0Q-16 3 -17 8Q-18 12 -19 17L-22 36ZM11 6 7 -2Q11 -4 14 -7Q16 -10 18 -15Q19 -19 20 -24L21 -36H34L33 -23Q32 -17 30 -11Q28 -5 23 -1Q18 4 11 6Z',  # א
    'M8 36V-12Q8 -18 5 -21Q2 -24 -4 -24H-27L-26 -36H-3Q9 -36 15 -30Q22 -24 22 -12V26Q21 29 19 31Q18 34 16 36ZM-31 36V25H31L29 36Z',  # ב
    'M8 37 4 21H3Q1 25 -1 27Q-3 30 -6 32Q-8 34 -11 35Q-14 36 -18 36H-20V25H-19Q-15 25 -12 23Q-8 22 -6 20Q-3 18 -1 16Q1 14 2 12V-16Q2 -21 0 -23Q-2 -24 -7 -24H-14L-13 -36H-3Q3 -36 7 -34Q11 -31 14 -27Q16 -23 16 -17V16L20 34Z',  # ג
    'M-29 -24V-36H29L28 -24ZM4 36V-15Q4 -16 4 -18Q5 -20 6 -22Q7 -24 8 -24H19Q18 -24 18 -22Q17 -20 17 -18V36Z',  # ד
    'M18 36V-12Q18 -18 15 -21Q11 -24 5 -24H-31L-30 -36H6Q18 -36 25 -30Q31 -24 31 -12V36ZM-29 36V-4L-16 -5V36Z',  # ה
    'M-2 36V-36H12V36ZM-12 -24 -10 -36H7V-24Z',  # ו
    'M-7 36Q-8 31 -9 25Q-10 20 -10 15Q-11 9 -11 5Q-12 0 -12 -3Q-12 -6 -11 -11Q-10 -15 -7 -19Q-4 -22 2 -25L15 -24Q9 -23 6 -19Q3 -16 2 -12Q1 -8 2 -4Q2 -1 2 4Q3 9 4 15Q4 21 5 26Q6 32 7 36ZM-16 -24V-36H17L15 -24Z',  # ז
    'M9 -36Q21 -36 27 -30Q34 -24 34 -12V36H20V-12Q20 -18 17 -21Q14 -24 8 -24H-12Q-13 -24 -13 -21Q-14 -18 -14 -12V36H-27V-8Q-27 -13 -26 -18Q-25 -22 -23 -24L-25 -25V-36ZM-34 -24 -32 -36H-3V-24Z',  # ח
    'M0 37Q-16 37 -24 27Q-33 17 -33 -3V-36H-19V-3Q-19 11 -14 19Q-9 26 -1 26Q9 26 14 19Q19 11 19 -3Q19 -14 16 -20Q14 -26 6 -25Q4 -26 2 -25Q-1 -25 -3 -24V-35Q0 -35 3 -36Q6 -36 9 -36Q21 -36 27 -28Q33 -19 33 -3Q33 17 24 27Q15 37 0 37Z',  # ט
    'M-2 5V-36H12V5ZM-12 -24 -10 -36H6V-24Z',  # י
    'M-26 36V25H-6Q3 25 8 19Q13 12 13 1Q13 -12 8 -18Q3 -24 -6 -24H-26L-25 -36H-6Q10 -36 18 -26Q26 -17 26 1Q26 18 18 27Q10 36 -6 36Z',  # כ
    'M-15 -36H28L27 -27L5 36H-8L12 -24H-28V-54L-15 -55Z',  # ל
    'M-34 36 -26 -7 -36 -36H-22L-17 -18H-16Q-15 -21 -13 -25Q-11 -29 -8 -31Q-5 -34 -1 -35Q3 -37 8 -37Q16 -37 23 -33Q29 -29 32 -21Q36 -14 36 -2V-1Q36 10 32 19Q28 27 21 31Q15 36 4 36H-7L-6 25H4Q13 25 18 18Q22 11 22 -1V-2Q22 -10 20 -15Q18 -21 14 -23Q11 -25 6 -25Q1 -25 -2 -24Q-6 -22 -8 -19Q-10 -17 -11 -13Q-12 -9 -13 -5L-20 36Z',  # מ
    'M3 36V-16Q3 -19 2 -21Q1 -23 -1 -24Q-2 -24 -5 -24H-13L-11 -36H-2Q7 -36 12 -31Q16 -26 16 -17V36ZM-16 36V25H9V36Z',  # נ
    'M1 37Q-15 37 -22 28Q-30 20 -30 3V1Q-30 -7 -28 -13Q-25 -20 -21 -24V-25L-9 -26L-10 -24Q-13 -21 -15 -15Q-17 -9 -17 -1Q-17 13 -13 20Q-8 26 1 26Q11 26 16 19Q21 11 21 -3Q21 -13 17 -19Q14 -24 5 -24H-34L-32 -36H5Q20 -36 27 -27Q34 -19 34 -3Q34 16 26 27Q18 37 1 37Z',  # ס
    'M-32 40 -32 29 -6 24Q-1 23 3 20Q7 18 10 14Q13 10 14 3Q16 -5 17 -16L18 -36H32L30 -16Q30 -7 28 1Q27 8 25 13Q22 19 18 23Q14 27 8 30Q2 33 -6 35ZM-13 30 -28 -35 -15 -36 -4 12Q-3 15 -4 18Q-4 22 -5 25Q-6 28 -8 30Z',  # ע
    'M-29 36V25H-6Q2 25 7 22Q12 19 15 13Q17 7 17 0Q17 -12 13 -19Q8 -26 -2 -26Q-10 -26 -14 -22Q-18 -18 -18 -12Q-18 -7 -16 -4Q-14 -1 -9 0Q-8 0 -7 1Q-6 1 -5 1L-7 11Q-8 11 -9 11Q-11 11 -14 10Q-22 9 -27 3Q-31 -3 -31 -12Q-31 -19 -28 -25Q-24 -30 -18 -34Q-11 -37 -2 -37Q14 -37 22 -27Q31 -17 31 0Q31 11 27 19Q22 27 14 32Q5 36 -7 36Z',  # פ
    'M16 36 -29 -36H-13L7 -1L26 28ZM-29 36V25H22L26 28L25 36ZM6 8 2 -1Q6 -3 8 -5Q10 -8 12 -11Q13 -15 13 -18Q14 -22 14 -24L16 -36H29L28 -23Q27 -19 26 -15Q25 -10 22 -6Q20 -1 16 2Q12 6 6 8Z',  # צ
    'M-1 36 18 -25H-33L-31 -36H33L32 -27L13 36ZM-30 59V-8L-16 -9V58Z',  # ק
    'M12 36V-12Q12 -18 9 -21Q6 -24 -1 -24H-25L-24 -36H0Q13 -36 19 -30Q25 -24 25 -12V36Z',  # ר
    'M0 36Q-12 36 -20 32Q-29 27 -33 17Q-37 8 -37 -6V-36H-24V-6Q-24 5 -21 12Q-19 19 -13 22Q-8 26 -1 26H0Q8 26 13 22Q19 19 21 12Q24 5 24 -6V-36H37V-6Q37 8 33 17Q29 27 20 32Q12 36 1 36ZM-28 8 -28 -1Q-21 -1 -16 -3Q-11 -6 -9 -11Q-7 -16 -7 -24V-36H7V-25Q7 -17 5 -11Q3 -5 -1 0Q-5 4 -12 6Q-19 8 -28 8Z',  # ש
    'M22 36V-12Q22 -18 19 -21Q16 -24 10 -24H-22V-36H11Q23 -36 29 -30Q36 -24 36 -12V36ZM-36 36 -34 25H-30Q-27 25 -25 24Q-24 23 -23 21Q-22 18 -22 15V-33H-9V15Q-9 25 -13 31Q-18 36 -27 36ZM-33 -24 -32 -36H-15V-24Z',  # ת
    'M-23 43V-43H23V-32H-10V43Z',  # Γ
    'M-38 43V36L-7 -43H7L38 36V43ZM-23 32H23L5 -17Q4 -18 3 -21Q2 -24 1 -27Q0 -29 0 -31Q-1 -29 -1 -26Q-2 -23 -3 -21Q-4 -19 -5 -17Z',  # Δ
    'M-17 5V-6H17V5ZM40 0Q40 10 37 18Q35 26 30 32Q25 38 18 41Q10 44 0 44Q-10 44 -18 41Q-25 38 -30 32Q-35 26 -38 18Q-40 10 -40 0Q-40 -13 -36 -23Q-31 -33 -22 -39Q-13 -44 0 -44Q13 -44 22 -39Q31 -33 35 -23Q40 -13 40 0ZM-26 0Q-26 10 -23 18Q-21 25 -15 29Q-9 33 0 33Q9 33 15 29Q21 25 23 18Q26 10 26 0Q26 -15 20 -24Q14 -33 0 -33Q-9 -33 -15 -29Q-21 -25 -23 -18Q-26 -10 -26 0Z',  # Θ
    'M-38 43 -7 -43H7L38 43H24L4 -17Q4 -18 3 -21Q2 -24 1 -27Q0 -30 0 -31Q-1 -29 -1 -26Q-2 -23 -3 -21Q-3 -18 -4 -17L-24 43Z',  # Λ
    'M-30 43V32H30V43ZM-23 4V-8H23V4ZM-28 -32V-43H28V-32Z',  # Ξ
    'M-33 43V-43H33V43H20V-32H-20V43Z',  # Π
    'M-30 43V32L-3 -2L-29 -33V-43H29V-32H-1Q-4 -32 -7 -32Q-11 -32 -13 -32L11 -4V-1L-16 32Q-11 32 -7 32Q-3 32 1 32H30V43Z',  # Σ
    'M-6 43V32Q-18 32 -26 29Q-34 26 -38 21Q-42 16 -44 10Q-46 4 -46 -2Q-46 -8 -44 -14Q-42 -20 -37 -24Q-33 -29 -25 -32Q-18 -35 -6 -35V-43H6V-35Q18 -35 25 -32Q33 -29 37 -24Q42 -20 44 -14Q46 -8 46 -2Q46 4 44 10Q42 16 38 21Q33 26 26 29Q18 32 6 32V43ZM-6 22V-24Q-17 -24 -22 -21Q-28 -18 -30 -13Q-33 -8 -33 -2Q-33 5 -30 10Q-28 15 -22 18Q-16 21 -6 22ZM6 22Q16 21 22 18Q28 15 30 10Q33 5 33 -2Q33 -8 30 -13Q28 -18 22 -21Q17 -24 6 -24Z',  # Φ
    'M-6 43V21Q-15 20 -21 18Q-27 15 -31 11Q-35 6 -38 0Q-40 -7 -40 -15V-43H-27V-15Q-27 -5 -24 0Q-22 5 -17 8Q-12 10 -6 10V-43H6V10Q12 10 17 8Q21 5 24 0Q27 -5 27 -15V-43H40V-15Q40 -4 36 4Q32 12 25 16Q17 20 6 21V43Z',  # Ψ
    'M-40 44V32H-22Q-27 29 -31 24Q-35 19 -37 12Q-40 5 -40 -3Q-40 -15 -35 -24Q-30 -33 -22 -38Q-13 -44 0 -44Q13 -44 21 -38Q30 -33 35 -24Q40 -15 40 -3Q40 5 37 12Q35 19 31 24Q27 29 22 32H40V44H7V33Q14 28 18 22Q23 17 24 11Q26 5 26 -2Q26 -11 23 -18Q20 -25 15 -28Q9 -32 0 -32Q-9 -32 -15 -28Q-20 -25 -23 -18Q-26 -11 -26 -2Q-26 5 -24 11Q-23 17 -19 22Q-14 28 -7 33V44Z',  # Ω
    'M-8 34Q-15 34 -21 30Q-27 26 -30 19Q-33 11 -33 0Q-33 -16 -26 -25Q-19 -34 -7 -34Q-3 -34 1 -32Q5 -31 8 -29Q10 -27 12 -24H13L14 -32H25V16Q25 20 26 22Q28 23 30 23Q31 23 32 23Q33 23 33 23V32Q33 32 32 33Q30 33 29 33Q27 34 26 34Q21 34 18 31Q15 29 13 24H12Q11 27 8 29Q5 31 1 32Q-3 34 -8 34ZM-4 23Q2 23 6 21Q9 19 11 14Q12 9 12 1V0Q12 -11 9 -17Q5 -23 -4 -23Q-12 -23 -16 -17Q-20 -11 -20 0Q-20 12 -16 17Q-12 23 -4 23Z',  # α
    'M-29 60V-32Q-29 -42 -25 -48Q-22 -55 -15 -57Q-9 -60 -1 -60Q7 -60 13 -58Q19 -55 22 -50Q25 -45 25 -37Q25 -32 23 -27Q20 -23 16 -21Q13 -18 8 -17V-17Q14 -16 19 -13Q24 -10 26 -5Q29 -1 29 7Q29 15 25 21Q22 27 15 30Q9 33 1 33Q-5 33 -9 32Q-12 31 -16 29V60ZM0 22Q7 22 12 18Q16 14 16 6Q16 0 14 -4Q12 -8 8 -10Q4 -11 0 -11H-9V-21H-1Q3 -21 6 -23Q9 -25 10 -28Q12 -32 12 -36Q12 -43 8 -47Q4 -50 -1 -50Q-5 -50 -9 -49Q-12 -47 -14 -43Q-16 -39 -16 -32V18Q-13 20 -9 21Q-6 22 0 22Z',  # β
    'M-7 45V20L-30 -45H-17L-5 -10Q-4 -7 -3 -4Q-2 0 -1 3Q0 7 1 9H1Q7 2 11 -6Q14 -14 16 -24Q17 -33 17 -45H30Q30 -32 28 -22Q26 -11 20 -1Q15 9 6 20V45Z',  # γ
    'M0 46Q-9 46 -15 43Q-22 40 -26 33Q-30 27 -30 18Q-30 10 -27 5Q-25 -1 -20 -5Q-15 -8 -9 -11Q-12 -13 -14 -15Q-17 -17 -18 -20Q-20 -24 -20 -28Q-20 -33 -17 -37Q-15 -41 -9 -44Q-4 -46 4 -46Q10 -46 14 -45Q19 -44 22 -42Q25 -40 27 -39L22 -29Q18 -32 14 -34Q9 -37 4 -37Q0 -37 -3 -35Q-6 -34 -7 -32Q-8 -30 -8 -28Q-8 -26 -6 -24Q-5 -22 -2 -20Q0 -18 6 -15Q16 -10 21 -5Q26 1 28 6Q30 11 30 17Q30 27 26 34Q22 40 15 43Q8 46 0 46ZM0 36Q6 36 10 34Q14 31 15 27Q17 22 17 17Q17 12 15 7Q14 3 10 0Q6 -3 1 -6Q-3 -4 -6 -2Q-10 0 -12 3Q-15 5 -16 9Q-17 13 -17 17Q-17 23 -15 27Q-13 31 -9 34Q-5 36 0 36Z',  # δ
    'M3 34Q-11 34 -18 28Q-24 23 -24 15Q-24 7 -20 4Q-16 0 -11 -1V-2Q-16 -3 -19 -7Q-22 -10 -22 -16Q-22 -22 -19 -25Q-16 -29 -11 -31Q-5 -34 3 -34Q9 -34 15 -32Q21 -31 24 -29L21 -19Q16 -21 12 -22Q8 -23 3 -23Q-4 -23 -7 -21Q-10 -19 -10 -15Q-10 -10 -6 -8Q-2 -6 4 -6H12V4H4Q-1 4 -5 5Q-8 6 -10 8Q-11 10 -11 14Q-11 19 -7 21Q-3 23 4 23Q10 23 14 22Q19 21 23 19V30Q19 32 14 33Q9 34 3 34Z',  # ε
    'M7 58Q9 54 10 50Q12 46 12 43Q12 41 11 39Q10 38 8 37Q6 36 1 35Q-8 32 -14 29Q-20 26 -22 21Q-25 17 -25 10Q-25 3 -22 -4Q-19 -11 -13 -18Q-8 -25 -1 -34L10 -49Q10 -49 7 -48Q4 -48 1 -48Q-3 -48 -6 -48H-21V-58H25V-50L7 -27Q1 -18 -3 -12Q-8 -6 -10 -1Q-12 4 -12 8Q-12 12 -10 15Q-9 18 -5 20Q-1 22 7 24Q13 26 17 27Q21 29 23 32Q24 35 24 40Q24 43 24 46Q23 49 22 52Q20 55 19 58Z',  # ζ
    'M15 47V-22Q15 -29 12 -33Q9 -37 2 -37Q-4 -37 -8 -34Q-12 -32 -13 -26Q-15 -21 -15 -14V19H-27V-46H-17L-16 -38H-15Q-13 -41 -10 -43Q-7 -45 -3 -46Q1 -47 5 -47Q12 -47 17 -45Q22 -42 25 -37Q27 -32 27 -24V47Z',  # η
    'M0 46Q-10 46 -17 41Q-23 35 -27 25Q-30 14 -30 0Q-30 -15 -27 -25Q-24 -35 -17 -41Q-11 -46 0 -46Q10 -46 17 -41Q23 -36 26 -25Q30 -15 30 0Q30 14 27 25Q24 35 17 41Q11 46 0 46ZM0 36Q6 36 9 33Q13 30 15 23Q17 15 17 4H-17Q-17 15 -15 22Q-13 30 -10 33Q-6 36 0 36ZM-17 -6H17Q16 -16 15 -23Q13 -30 9 -33Q5 -36 0 -36Q-6 -36 -9 -33Q-13 -30 -15 -23Q-16 -16 -17 -6Z',  # θ
    'M24 46Q21 46 19 46Q17 45 15 43Q14 40 13 37L4 14Q4 11 3 9Q2 6 1 3Q0 0 -1 -2Q-2 -5 -2 -7H-2Q-3 -2 -5 3Q-6 8 -8 13L-18 45H-32L-8 -19L-11 -26Q-13 -32 -16 -34Q-20 -36 -25 -36Q-27 -36 -29 -36Q-30 -36 -32 -35V-46Q-31 -46 -29 -46Q-28 -46 -27 -46Q-25 -46 -23 -46Q-17 -46 -12 -45Q-8 -43 -4 -38Q-1 -34 2 -27L23 29Q24 32 25 34Q26 35 26 35Q27 36 28 36Q29 36 30 36Q31 36 32 35V45Q31 45 30 46Q28 46 27 46Q25 46 24 46Z',  # λ
    'M-32 47V-47H-19V-6Q-19 1 -16 5Q-12 9 -6 9Q3 9 7 3Q11 -3 11 -14V-47H24V2Q24 6 25 7Q26 9 28 9Q29 9 30 9Q32 8 32 8V18Q31 18 30 18Q29 19 28 19Q26 19 25 19Q20 19 17 17Q14 15 12 9H11Q9 12 7 15Q4 17 1 18Q-2 19 -6 19Q-11 19 -14 18Q-17 16 -19 14H-20Q-20 16 -19 20Q-19 23 -19 28V47Z',  # μ
    'M7 58Q9 54 10 50Q12 46 12 43Q12 41 11 39Q11 38 8 37Q6 36 2 35Q-7 33 -13 30Q-19 27 -22 22Q-25 17 -25 9Q-25 3 -23 -2Q-20 -6 -16 -9Q-12 -12 -7 -14V-15Q-12 -16 -15 -18Q-18 -20 -19 -23Q-21 -27 -21 -31Q-21 -36 -19 -40Q-16 -43 -13 -45Q-9 -48 -3 -49Q-5 -49 -8 -49Q-11 -48 -13 -48Q-16 -48 -18 -48H-21V-58H25V-49H21Q15 -49 10 -48Q4 -47 0 -45Q-4 -44 -6 -40Q-9 -37 -9 -32Q-9 -28 -7 -25Q-5 -22 -1 -21Q3 -19 10 -19H23V-9H10Q2 -9 -3 -7Q-8 -5 -10 -1Q-12 3 -12 8Q-12 13 -10 16Q-8 19 -3 21Q1 23 8 24Q15 26 18 28Q22 30 23 33Q25 36 25 39Q25 43 24 46Q23 49 22 52Q21 55 19 58Z',  # ξ
    'M27 33Q20 33 16 29Q13 25 13 16V-23H-12V32H-25V-23H-38V-33H38V-23H25V15Q25 19 27 21Q28 23 31 23Q33 23 34 22Q36 22 37 21V31Q36 32 33 32Q30 33 27 33Z',  # π
    'M-29 47V-14Q-29 -25 -26 -33Q-22 -40 -16 -44Q-9 -47 -1 -47Q9 -47 15 -43Q22 -39 26 -32Q29 -24 29 -13Q29 -3 25 4Q22 12 15 16Q9 20 1 20Q-4 20 -8 18Q-13 17 -16 15H-17Q-17 17 -17 21Q-16 25 -16 31V47ZM0 10Q5 10 8 7Q12 4 14 -1Q16 -6 16 -13Q16 -26 12 -31Q7 -37 -1 -37Q-9 -37 -12 -31Q-16 -26 -16 -15V4Q-13 7 -9 8Q-5 10 0 10Z',  # ρ
    'M-3 33Q-12 33 -18 29Q-25 25 -29 18Q-32 11 -32 1Q-32 -11 -28 -19Q-24 -26 -16 -30Q-9 -33 2 -33H32V-23H18Q21 -20 23 -17Q25 -13 26 -9Q27 -4 27 1Q27 7 25 13Q23 19 20 23Q16 28 10 30Q5 33 -3 33ZM-3 22Q3 22 7 20Q11 17 12 12Q14 7 14 1Q14 -4 13 -9Q12 -13 11 -17Q9 -20 6 -23H2Q-5 -23 -10 -21Q-15 -19 -17 -13Q-19 -8 -19 1Q-19 7 -18 12Q-16 17 -12 20Q-9 22 -3 22Z',  # σ
    'M-6 60V32Q-16 31 -23 27Q-31 23 -35 16Q-39 8 -39 -1Q-39 -11 -35 -18Q-31 -25 -24 -29Q-17 -33 -6 -34V-60H6V-34Q16 -33 24 -29Q31 -25 35 -18Q39 -11 39 -1Q39 8 35 16Q31 23 24 27Q17 31 6 32V60ZM-6 22V-24Q-13 -24 -17 -21Q-21 -18 -24 -13Q-26 -8 -26 -1Q-26 6 -24 11Q-21 16 -17 19Q-13 22 -6 22ZM6 22Q13 21 17 19Q21 16 24 11Q26 6 26 -1Q26 -11 21 -17Q16 -23 6 -24Z',  # φ
    'M-7 60V32Q-16 32 -23 29Q-30 26 -34 19Q-38 12 -38 0V-33H-25V0Q-25 9 -23 13Q-21 18 -16 20Q-12 21 -7 22V-60H6V22Q12 21 16 18Q21 16 23 11Q25 6 25 -3Q25 -11 24 -18Q23 -25 21 -33H34Q36 -25 37 -18Q38 -11 38 -3Q38 10 34 17Q29 25 22 28Q15 32 6 32V60Z',  # ψ
    'M-18 33Q-26 33 -31 29Q-36 25 -39 17Q-42 10 -42 0Q-42 -11 -39 -20Q-35 -28 -31 -33H-18Q-21 -30 -24 -25Q-26 -20 -28 -14Q-29 -8 -29 0Q-29 11 -26 17Q-23 23 -17 23Q-13 23 -11 21Q-8 19 -7 15Q-6 12 -6 7V-11H6V7Q6 12 7 16Q8 19 11 21Q13 23 17 23Q21 23 24 20Q26 17 28 12Q29 7 29 0Q29 -7 28 -13Q27 -19 24 -24Q22 -29 18 -33H31Q34 -29 37 -24Q39 -19 40 -13Q42 -7 42 0Q42 10 39 17Q36 25 31 29Q26 33 18 33Q11 33 7 30Q2 27 0 20H0Q-2 24 -4 27Q-6 30 -10 32Q-13 33 -18 33Z',  # ω
]
L = lambda d, c, w, x_='': f'<path fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" d="{d}" {x_}/>'
glow = lambda d, w=2.6, c=GREEN: L(d, c, w * 4.5, 'opacity=".16"') + L(d, c, w)
C = lambda x, y, r, c, x_='': f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{c}" {x_}/>'
SHADES = (WHITE, PALE, GREEN, '#27cc65', MID, '#118041', DIM, '#083d1e')


def pick(r, i): return r.randrange(HEB) if i % 2 else r.randrange(HEB, len(LETTERS))
def column(r, x, y, n, s, dim=0, low=None):
    """One stream of letters whose brightest is at y, the rest fading upward; a list of (shade, letter, x, y)."""
    o = r.randrange(2); return [(min(len(SHADES) - 1, dim + (0 if i == 0 else 1 if i < 2 else 2 + round((i - 2) / max(1, n - 3) * 5))), pick(r, i + o), x, y - i * s) for i in range(n)]
def draw(q, s, used=None):
    k = s * .0105; g = {}
    for c, i, x, y in q: g.setdefault(c, []).append(f'<use href="#c{i}" transform="translate({f(x)} {f(y)}) scale({k:.3f})"/>')
    return ''.join(f'<g fill="{SHADES[c]}">{"".join(v)}</g>' for c, v in g.items())
def defs(ids=None): return ''.join(f'<path id="c{i}" d="{d}"/>' for i, d in enumerate(LETTERS) if ids is None or i in ids)
def rain(seed, x0, x1, y0, y1, s=20, gap=1.15, dim=0, full=.8):
    """Falling letters over a whole picture; needs defs()."""
    r = random.Random(seed); q = []; x = x0
    while x < x1:
        y = y0 + r.uniform(0, 1) * (y1 - y0) * .6
        while y < y1 + s * 16:
            n = r.randrange(7, 22)
            if r.random() < full: q += [c for c in column(r, x, y, n, s, dim) if y0 - s < c[3] < y1 + s]
            y += s * (n + r.uniform(2, 14))
        x += s * gap
    return draw(q, s)
def sheet(seed, w, h, s, n, dim=0, o=1.):
    """A piece of falling letters that repeats both ways, as a CSS background."""
    r = random.Random(seed); q = []; xs = [w * (i + .5) / n for i in range(n)]
    for x in xs:
        y = r.uniform(0, h); m = r.randrange(9, min(24, int(h / s) - 3))
        for c, i, X, Y in column(r, x, y, m, s, dim): q += [(c, i, X, Y % h + d) for d in ((0, h, -h) if Y % h < s or Y % h > h - s else (0,))]
    g = f"<defs>{defs({c[1] for c in q})}</defs><g opacity='{o}'>{draw(q, s)}</g>".replace('"', "'"); return 'url("data:image/svg+xml,' + f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}'>{g}</svg>".replace('<', '%3C').replace('>', '%3E').replace('#', '%23') + '")'


PILLS = ''.join(f'<linearGradient id="{i}" x2="0" y2="1"><stop stop-color="{a}"/><stop offset=".3" stop-color="{b}"/><stop offset=".75" stop-color="{c}"/><stop offset="1" stop-color="{d}"/></linearGradient>' for i, a, b, c, d in (('pr', '#ff9a8c', '#f0301f', '#a30f08', '#5a0503'), ('pb', '#9cc8ff', '#2478f0', '#0c3f9c', '#052052')))
def pill(c, a=0):
    """A capsule, 190 long, middle at 0,0."""
    return f'<g transform="rotate({a})"><rect x="-95" y="-35" width="190" height="70" rx="35" fill="url(#{c})"/><path d="M4 -35V35" stroke="#000" stroke-opacity=".4" stroke-width="3"/><path d="M8 -35V35" stroke="#fff" stroke-opacity=".3" stroke-width="2"/><rect x="-72" y="-25" width="66" height="11" rx="5.5" fill="#fff" opacity=".65"/><rect x="18" y="-25" width="44" height="9" rx="4.5" fill="#fff" opacity=".45"/><path d="M-70 29Q0 36 70 29" fill="none" stroke="#35f07c" stroke-opacity=".7" stroke-width="3" stroke-linecap="round"/></g>'
def floor(y, h, x=450, n=26, c=MID):
    """A floor of lines going off to a point at x, y."""
    d = ''.join(f'M{f(x+(i-n/2+.5)*14)} {y}L{f(x+(i-n/2+.5)*230)} {y+h}' for i in range(n)); k = [y + h * (i / 9) ** 2 for i in range(1, 10)]
    return L(d + ''.join(f'M-900 {f(v)}H1800' for v in k), c, 1.6, 'opacity=".7"')
def hallway():
    """A hallway of doors, every one shut and dark but the narrow one at its end; vanishing at 450,150; 340 high."""
    z = lambda t: 1 / (1 + t); X = lambda w, t: 450 + w * z(t); Y = lambda v, t: 150 + v * z(t); W, U, D = 1500, -420, 560; b = ''
    b += L(''.join(f'M{f(X(k*W,.3))} {f(Y(v,.3))}L{f(X(k*W,24))} {f(Y(v,24))}' for k in (-1, 1) for v in (U, D)), GREEN, 2.4)
    for i in range(13):
        t = 1.2 * 1.27 ** i - .2; u = t * 1.16 + .13
        for k in (-1, 1):
            p = [(X(k * W, t), Y(D, t)), (X(k * W, t), Y(-300, t)), (X(k * W, u), Y(-300, u)), (X(k * W, u), Y(D, u))]; d = 'M' + 'L'.join(f'{f(a)} {f(c)}' for a, c in p) + 'Z'
            m = t * .12 + u * .88; b += f'<path fill="{DARK}" d="{d}"/>' + L(d, (GREEN, '#27cc65', MID)[min(2, i // 4)], max(.8, 3.4 * z(t) ** .5)) + C(X(k * W, m), Y(140, m), max(1, 26 * z(m)), PALE)
    b += L(''.join(f'M{f(X(-W,t))} {f(Y(D,t))}H{f(X(W,t))}M{f(X(-W,t))} {f(Y(U,t))}H{f(X(W,t))}' for t in [.35 * 1.3 ** i for i in range(16)]), DIM, 1.4)
    e = 24; x0, y0, x1, y1 = X(-W, e), Y(U, e), X(W, e), Y(D, e); return b + f'<rect x="{f(x0)}" y="{f(y0)}" width="{f(x1-x0)}" height="{f(y1-y0)}" fill="{BLACK}" stroke="{GREEN}" stroke-width="1.6"/>' + C(450, 158, 120, 'url(#lo)') + f'<path fill="{WHITE}" d="M440 {f(y1)}V140H460V{f(y1)}Z"/>'
def telephone():
    """An old desk telephone with its receiver off the hook, about 330 wide; foot at y 0."""
    b = f'<path fill="{DARK}" d="M-96 0Q-100 -36 -60 -84L-44 -112H44L60 -84Q100 -36 96 0Z"/>' + glow('M-96 0Q-100 -36 -60 -84L-44 -112H44L60 -84Q100 -36 96 0ZM-44 -112V-126H-60M44 -112V-126H60M-60 -84H60') + glow('M46 -46A46 40 0 1 1 -46 -46A46 40 0 1 1 46 -46ZM17 -46A17 15 0 1 1 -17 -46A17 15 0 1 1 17 -46Z', 2)
    b += ''.join(C(33 * math.cos(a), -46 + 28 * math.sin(a), 5, GREEN) for a in [math.radians(-60 + i * 30) for i in range(10)])
    c = 'M-96 -14C-150 6 -150 -30 -132 -34S-112 0 -142 4S-176 -20 -164 -32S-146 -2 -178 0'; h = 'M-300 -20Q-306 -46 -282 -52L-262 -50Q-236 -66 -208 -50L-190 -52Q-164 -46 -170 -20Q-172 -6 -188 -8Q-204 -10 -204 -28Q-236 -40 -266 -28Q-266 -10 -282 -8Q-298 -6 -300 -20Z'
    return glow(c, 2.4) + b + put(f'<path fill="{DARK}" d="{h}"/>' + glow(h), 0, 6) + glow('M-330 -30Q-342 -44 -334 -60M-346 -22Q-366 -46 -352 -74', 2.2)
def city(seed, low, x0=-900, x1=1800, k=1.):
    """A city by night in green lines and lit windows."""
    r = random.Random(seed); b = w_ = ''; x = x0
    while x < x1:
        w, h = round(r.uniform(44, 96) * k), round(r.uniform(70, 250) * k * (1 - .25 * abs(x - 450) / 1350)); X = round(x); t = low - h; top = r.choice((f'h{w}', f'h{w*.3:.0f}v-{16*k:.0f}h{w*.4:.0f}v{16*k:.0f}h{w-round(w*.3)-round(w*.4)}', f'h{w*.5:.0f}v-{34*k:.0f}v{34*k:.0f}h{w-round(w*.5)}'))
        d = f'M{X} {low}V{t}{top}V{low}'; b += f'<path fill="{DARK}" d="{d}Z"/>' + L(d, r.choice((GREEN, MID, '#27cc65')), 2)
        for i in range(int(w // (13 * k))):
            for j in range(int(h // (17 * k)) - 1):
                if r.random() < .5: w_ += f'M{X+6*k+i*12.5*k:.0f} {t+10*k+j*16*k:.0f}h{6*k:.0f}v{8*k:.0f}h-{6*k:.0f}z'
        x += w + r.uniform(2, 12) * k
    return b + P('#27cc65', w_)
def ripples(xs, h):
    """Things stopped in the air, with rings about them; middle at h/2."""
    b = ''
    for x, y, s in xs:
        b += ''.join(f'<ellipse cx="{f(x+42*s+i*17*s)}" cy="{y}" rx="{f((7+i*6)*s)}" ry="{f((20+i*15)*s)}" fill="none" stroke="{GREEN}" stroke-width="{f(max(1.2,3.2-i*.4))}" opacity="{.95-i*.14:.2f}"/>' for i in range(6))
        b += f'<g transform="translate({x} {y}) scale({s})">' + f'<path fill="{DARK}" d="M44 -13H4C-20 -13 -38 -5 -44 0C-38 5 -20 13 4 13H44Z"/>' + glow('M44 -13H4C-20 -13 -38 -5 -44 0C-38 5 -20 13 4 13H44ZM30 -13V13M23 -13V13', 2.4) + '</g>'
    return b
def doorway(h=360):
    """An open door with light in it, and the floor going to it."""
    return C(450, 170, 300, 'url(#lo)') + floor(h - 110, 110) + f'<path fill="{WHITE}" d="M398 {h-108}V66H502V{h-108}Z"/>' + P(DARK, f'M502 {h-108}V66L566 38V{h-72}Z') + glow(f'M390 {h-108}V58H510V{h-108}M502 66L566 38V{h-72}L502 {h-108}', 3) + C(554, 172, 5, PALE) + P('#dfffe9', f'M398 {h-108}H502L600 {h}H300Z').replace('/>', ' opacity=".35"/>')
LIGHT = '<radialGradient id="lo"><stop stop-color="#f2fff6"/><stop offset=".25" stop-color="#7dffb0" stop-opacity=".6"/><stop offset="1" stop-color="#35f07c" stop-opacity="0"/></radialGradient>'


def table():
    """A round glass table with a glass of water; the middle of its top at 0,0."""
    t = 'M-250 0A250 62 0 1 1 250 0A250 62 0 1 1 -250 0Z'
    b = L('M-26 60L-40 250M26 60L40 250', MID, 3) + f'<path fill="{DARK}" fill-opacity=".94" d="{t}"/>' + glow(t, 3) + glow('M-250 0V14A250 62 0 0 0 250 14V0', 2, MID)
    return b + f'<path fill="{GREEN}" fill-opacity=".2" d="M-31 -86L-26 4A26 7 0 0 0 26 4L31 -86A31 8 0 0 1 -31 -86Z"/>' + glow('M-37 -150L-26 4A26 7 0 0 0 26 4L37 -150A37 9 0 0 1 -37 -150A37 9 0 0 1 37 -150M-31 -86A31 8 0 0 0 31 -86A31 8 0 0 0 -31 -86', 2.4) + L('M-24 -120L-19 -30', WHITE, 3, 'opacity=".7"')
