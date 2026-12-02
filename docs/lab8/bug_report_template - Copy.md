# BUG-7: Fee question with the number written as a word gives a wrong total

Severity: major Where: backend (tools.py)


Steps: POST /v1/chat {"message": "tuition for 18 credits and two retakes"}

Expected: 9,450,000 VND
Actual: 8,100,000 VND (the retake credits were ignored)
Evidence: test_retake_number_as_word fails
