**SMART ATTENDANCE SYSTEM - COMPLETE STEP-BY-STEP GUIDE**

🎯 **PROJECT OVERVIEW**
An intelligent attendance monitoring system that uses 4 AI agents:

Data Agent - Manages student data
Observer Agent - Continuously monitors
Brain Agent - Makes intelligent decisions
Memory Agent - Learns from the past

Special Feature: Students with less than 75% attendance will receive a WhatsApp message from your number (6388533230)!

📋 **PREREQUISITES**
Python 3.8 or higher
Internet connection (for WhatsApp API)
Windows/Mac/Linux

🚀 **STEP 1: DOWNLOAD & SETUP**
**1.1 File Download**
Copy this code
Create a new file: smart_attendance.py
Paste all the code
Save the file

**1.2 Create Project Folder**
```bash
# Open Terminal/Command Prompt
  mkdir SmartAttendanceSystem
  cd SmartAttendanceSystem
# Paste smart_attendance.py here
```

🔧 **STEP 2: VIRTUAL ENVIRONMENT SETUP**
**For Windows:**
```cmd
# 1. Create virtual environment
python -m venv venv

# 2. Activate it
venv\Scripts\activate

# 3. Confirm activation (it will look like this)
(venv) C:\SmartAttendanceSystem>
```

**For Mac/Linux:**
```bash
# 1. Create virtual environment
python3 -m venv venv

# 2. Activate it
source venv/bin/activate

# 3. Confirm activation (it will look like this)
(venv) user@mac SmartAttendanceSystem %
```

📦 **STEP 3: INSTALL DEPENDENCIES**
**3.1 Basic Installation (In Terminal):**
```bash
# After virtual environment is active
pip install pandas schedule requests
```

**3.2 Ollama Setup (Optional but Recommended):**
```bash
# 1. Install Ollama
pip install ollama

# 2. Download models (open new terminal)
ollama pull tinyllama    # For fast monitoring
ollama pull llama2       # For smart decisions
ollama pull mistral      # For creative messages

# 3. Start Ollama server (in background)
ollama serve
# Leave this running in a separate terminal
```

🔧 **STEP 4: CUSTOMIZE YOUR SETTINGS**
**4.1 Edit Your Phone Number (IMPORTANT!)**
Open the file and go to line 233:

```python
# Lines 233-234 will look like this:
class WhatsAppFreeSender:
    def __init__(self):
        self.my_number = "6388533230"  # <-- ENTER YOUR NUMBER HERE
        self.demo_mode = True
```
Enter your number here:

```python
self.my_number = "91XXXXXXXXXX"  # Add 91 before your number
```

**4.2 Demo Student Number (Optional Change)**
Go to line 51 for the demo student:

```python
# Line 51:
'phone': ['9369721511',  # <-- This is the demo student's number
```
If you want to send demo messages to someone else, enter their number here.

🎮 **STEP 5: FIRST RUN & AUTO-SETUP**
**5.1 First Time Run:**
```bash
# In terminal (after virtual environment is active)
python smart_attendance.py
```

**5.2 What Will Happen on First Run:**
```
✅ Created folder: data/
✅ Created folder: database/
✅ Created folder: logs/
✅ Created folder: backups/
✅ Created folder: config/
✅ Created folder: templates/
✅ Created: data/students.csv with 5 demo students
✅ Created: config/settings.json
✅ Created: config/whatsapp_config.json
✅ Created: templates/student_template.txt
✅ Created: templates/parent_template.txt
✅ Created: database/attendance.db with 4 tables
✅ Created: .env file
```

**5.3 First Run Options:**
You will see 3 options:

```
1. Interactive Demo Mode (Recommended)
2. Run Continuous Monitoring
3. Quick Check (One-time)
```
Choose Option 1 (Demo Mode) - This is the easiest!

📱 **STEP 6: TEST WHATSAPP MESSAGES**
**6.1 Demo Mode Main Menu:**
```
🎮 INTERACTIVE DEMO MODE
============================================================
1. Check all students attendance
2. Send test message to Rahul (9369721511)  <-- CHOOSE THIS
3. Update attendance (mark absent)
4. View student data
5. Run continuous monitoring
6. Setup WhatsApp API
7. Exit
```

**6.2 Choose Option 2:**
```
📱 Sending demo WhatsApp message...

💬 Generating message for Rahul Sharma...
📊 Attendance: 65.2%

📝 Message Preview:
----------------------------------------
Hi Rahul,

📊 Attendance Alert:
Current: 65.2%
Required: 75%

Days attended: 9.8 out of 15
Days needed to reach 75%: 4

Please attend regularly from tomorrow.
Contact: 6388533230

- ABC College
----------------------------------------

Send this message? (yes/no): yes
```

**6.3 See Result:**
```
✅ Demo message prepared (Would send in real mode)
📱 To: 9369721511
📦 Message ID: demo_1700000000

📤 Also would send to parents:
   👨‍🦰 Father: 9111222333
   👩‍🦰 Mother: 9445566778
```

⚙️ **STEP 7: REAL WHATSAPP SETUP (Optional)**
**7.1 Create Meta Developer Account:**
Go to https://developers.facebook.com
Click "Create App"
Choose "Business"
App name: "College Attendance"

**7.2 Add WhatsApp Product:**
Click "Add Product" in app dashboard
Choose "WhatsApp"
Click "Set Up"

**7.3 Get Test Phone Number:**
Choose "WhatsApp" from left menu
Click "API Setup"
Click "Add phone number"
Get test number (it's free)

**7.4 Get Access Token:**
Click "Generate access token" on same page
Copy token (starts with EAA...)

**7.5 Update Config File:**
Open config/whatsapp_config.json file
Paste access token:

```json
{
    "access_token": "EAAYOURACCESSTOKENHERE",  # <-- Paste here
    "phone_number_id": "YOUR_PHONE_ID_HERE",
    ...
}
```

**7.6 Enable Real Mode:**
Open config/settings.json file
Change:

```json
"whatsapp": {
    "demo_mode": false,  # <-- Change to false
    ...
}
```

🔄 **STEP 8: CONTINUOUS MONITORING**
**8.1 Start System:**
Choose Option 2 from main menu:

```
Select mode:
1. Interactive Demo Mode (Recommended)
2. Run Continuous Monitoring  <-- CHOOSE THIS
3. Quick Check (One-time)
```

**8.2 System Running:**
```
🚀 Starting all agents...

👀 Observer Agent Started
📊 Threshold: 75%
⏰ Check interval: Every 1 hour
==================================================

🔍 Check #1 at 2024-01-15 10:30:00
----------------------------------------
⚠️  Rahul Sharma: 65.2% (Roll: 101)
⚠️  Amit Verma: 20.0% (Roll: 103)
⚠️  Neha Patel: 73.3% (Roll: 104)
⚠️  Raj Kumar: 53.3% (Roll: 105)

🚨 Found 4 students with low attendance

🧠 Brain Agent processing 4 alerts
🎯 Executing decision for Rahul Sharma
   Action: Send WhatsApp alert to student, parents
   Recipients: student, parents

🌈 SYSTEM STATUS: RUNNING
Agents Active:
  👀 Observer Agent - Monitoring every hour
  🧠 Brain Agent - Ready for decisions
  💾 Memory Agent - Learning from history
  📱 WhatsApp - Demo mode

Press Ctrl+C to stop
```

**8.3 Stop System:**
Press Ctrl+C in terminal.

📊 **STEP 9: VIEW REPORTS & DATA**
**9.1 To View Student Data:**
Choose Option 4 in demo mode:

```
📊 STUDENT DATA
============================================================

👤 Rahul Sharma (Roll: 101)
   📱 Phone: 9369721511
   👨 Father: 9111222333
   👩 Mother: 9445566778
   📊 Attendance: 65.2%
   📚 Class: 10th A
   ⚠️  Below 75% threshold!
```

**9.2 Check Log Files:**
logs/system.log - System activities
logs/whatsapp.log - WhatsApp messages history
logs/insights.json - AI learning insights

🔧 **STEP 10: CUSTOMIZE STUDENT DATA**
**10.1 Edit CSV File:**
Open data/students.csv file in Excel or Notepad:

```csv
roll_no,name,gender,phone,father_phone,mother_phone,faculty_phone,class,attendance_data
101,Rahul Sharma,M,9369721511,9111222333,9445566778,9778899001,10th A,"{'week1':[1,1,1,0,1],'week2':[1,0,1,1,1],'week3':[0,1,1,0,1]}"
```

**10.2 Add New Student:**
Add new line in this format:

```csv
106,Your Student Name,M/F,student_phone,father_phone,mother_phone,faculty_phone,Class,"{'week1':[1,1,1,1,1],'week2':[1,1,1,1,1],'week3':[1,1,1,1,1]}"
```

**10.3 Attendance Data Format:**
1 = Present
0 = Absent
week1: Monday to Friday (5 days)
Each week has 5 days of data

🚨 **TROUBLESHOOTING**
**Problem 1: Virtual environment not working**
Solution:

```bash
# Delete existing venv
rmdir /s venv  # Windows
rm -rf venv    # Mac/Linux

# Create fresh
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Mac/Linux
```

**Problem 2: Module not found error**
Solution:

```bash
# Install all dependencies
pip install pandas schedule requests ollama
```

**Problem 3: Ollama not working**
Solution:

```bash
# Check if Ollama running
ollama list

# If error, start server
ollama serve
# Run this in separate terminal
```

**Problem 4: WhatsApp messages not sending**
Solution:
Check demo_mode is true in settings.json
For real messages:
Complete Meta API setup
Update access token
Change demo_mode to false

📁 **FOLDER STRUCTURE (After First Run)**
```
SmartAttendanceSystem/
├── 📁 venv/                    # Virtual Environment
├── 📁 data/
│   └── students.csv           # Student database
├── 📁 database/
│   └── attendance.db          # SQLite database
├── 📁 logs/
│   ├── system.log
│   ├── whatsapp.log
│   └── insights.json
├── 📁 config/
│   ├── settings.json          # Main settings
│   └── whatsapp_config.json   # WhatsApp API config
├── 📁 templates/
│   ├── student_template.txt   # Message templates
│   └── parent_template.txt
├── 📁 backups/                # Auto backups
├── smart_attendance.py        # Main file
└── .env                       # Environment variables
```

🎯 **QUICK REFERENCE**
**Your Important Numbers:**
Your WhatsApp Number: Change in Line 233
Demo Student: Change in Line 51 (optional)

**Common Commands:**
```bash
# Start virtual environment
venv\Scripts\activate  # Windows
source venv/bin/activate  # Mac/Linux

# Run system
python smart_attendance.py

# Install packages
pip install pandas schedule requests ollama

# Stop system
Ctrl+C
```

**Main Features:**
✅ Auto-creates everything on first run
✅ 4 AI agents working together
✅ WhatsApp messages from your number
✅ Continuous monitoring
✅ LLM-powered intelligent messages
✅ Learning from history
✅ No coding needed - just follow steps

📞 **SUPPORT**
**If You Have Problems:**
Check logs: Check logs/system.log file
Verify CSV format: Whether data is correct or not
Check virtual environment: Whether active or not
All dependencies installed: Check with pip list

**Common Issues Solved:**
File not found error → Run first time
Module error → Install dependencies
WhatsApp not sending → Check demo mode

🎉 **CONGRATULATIONS!**
Your Smart Attendance System is now ready!

Now you can:
Send alerts to students with less than 75% attendance
Automatically send messages to parents
Send notification to faculty
System will automatically check every 1 hour
AI agents will continuously improve

Remember:
Don't forget to enter your number on Line 233
All files will auto-create on first run
Test with demo mode then enable real mode

Start the system and improve students' attendance! 🚀