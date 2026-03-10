# TODO: Integrate Backend API for Answer Evaluation

## Task Summary
Update the dashboard.html to use backend API for similarity calculation using TF-IDF, and display confidence score on result page.

## Plan

### Step 1: Update backend/schemas.py ✅
- Add EvaluationResponse schema with similarity_score, marks, max_marks, confidence_score, model_answer, student_answer

### Step 2: Update backend/routers/evaluation.py ✅
- Update /evaluate endpoint to return confidence_score
- Return model_answer and student_answer for display
- Use the new response schema

### Step 3: Update frontend/dashboard.html ✅
- Modify analyze() function to:
  1. Collect form data (subject, question, model_answer, student_answer, max_marks)
  2. Handle file uploads (read text files)
  3. Call backend API at POST /evaluate
  4. Calculate confidence score (confidence = (marks/max_marks) * 100)
  5. Store complete result in localStorage
  6. Navigate to result.html

### Step 4: Update frontend/result.html ✅
- Add confidence score display below similarity score
- Ensure all result fields are properly displayed

## Status: COMPLETED ✅

