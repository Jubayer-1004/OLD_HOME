# Nurse Dashboard Backend

## Run
1. MySQL/MariaDB চালু করো (XAMPP হলে MySQL Start)।
2. backend ফোল্ডারে:
   pip install -r requirements.txt
   python seed_nurse.py
   uvicorn main:app --reload
3. ব্রাউজারে http://127.0.0.1:8000/docs খুললে সব API test করা যাবে।

## API (/api/nurse)
| Page | Path |
|---|---|
| Overview | GET /overview, /care-tasks |
| My Residents | GET /residents |
| Appointments | /appointments |
| Daily Care Tasks | /care-tasks |
| Health Observations | /observations |
| Medical Records | /medical-records |
| Medicine Schedule | /medicines |
| Emergency Alerts | /emergency-alerts |
| Profile | GET, PUT /profile |

CRUD path গুলোতে: GET, POST, PUT /{id}, PATCH /{id}/status ({"status": "..."}), DELETE /{id}

## বাকি আছে
- Login/authentication নেই, তাই API গুলো এখন যে কেউ call করতে পারে। Password change-ও এজন্য নেই।
- Frontend এখনো এই API call করে না।
- Medicine-এর status প্রতিদিন আলাদা করে রাখা হয় না (frontend-এর মতোই)।
- residents table Admin-এর সাথেও লাগবে, team-কে জানাও।
