"""
SMART ATTENDANCE MONITORING SYSTEM
One File Solution - Auto-creates everything on first run
Your Number: 6388533230 | Demo Student: 9369721511
"""

import os
import sys
import json
import pandas as pd
import sqlite3
import time
import schedule
from datetime import datetime, timedelta
from pathlib import Path
import hashlib
import threading
import random
from typing import Dict, List, Any, Optional

# Try to import optional dependencies
try:
    from ollama import Client
    OLLAMA_AVAILABLE = True
except ImportError:
    OLLAMA_AVAILABLE = False
    print("⚠️  Ollama not installed. Install with: pip install ollama")

try:
    import requests
    REQUESTS_AVAILABLE = True
except ImportError:
    REQUESTS_AVAILABLE = False
    print("⚠️  Requests not installed. Install with: pip install requests")

# ============================================================================
# AUTO-CREATE FOLDERS AND FILES ON FIRST RUN
# ============================================================================

class AutoFileCreator:
    """Automatically creates all necessary files and folders"""
    
    @staticmethod
    def create_project_structure():
        """Create complete project structure"""
        folders = [
            "data",
            "database", 
            "logs",
            "backups",
            "config",
            "templates"
        ]
        
        for folder in folders:
            os.makedirs(folder, exist_ok=True)
            print(f"✅ Created folder: {folder}/")
        
        # Create all necessary files
        AutoFileCreator.create_students_csv()
        AutoFileCreator.create_config_files()
        AutoFileCreator.create_template_files()
        AutoFileCreator.create_database()
        AutoFileCreator.create_env_file()
        
        print("\n🎉 Project structure created successfully!")
    
    @staticmethod
    def create_students_csv():
        """Create students.csv with demo data"""
        data = {
            'roll_no': [101, 102, 103, 104, 105],
            'name': ['Rahul Sharma', 'Priya Singh', 'Amit Verma', 'Neha Patel', 'Raj Kumar'],
            'gender': ['M', 'F', 'M', 'F', 'M'],
            'phone': ['9369721511', '9876543210', '9898989898', '9777777777', '9666666666'],
            'father_phone': ['9111222333', '9223344556', '9334455667', '9445566778', '9556677889'],
            'mother_phone': ['9445566778', '9556677889', '9667788990', '9778899001', '9889900112'],
            'faculty_phone': ['9778899001', '9778899001', '9778899001', '9778899001', '9778899001'],
            'class': ['10th A', '10th A', '10th B', '10th B', '10th C'],
            'attendance_data': [
                "{'week1':[1,1,1,0,1],'week2':[1,0,1,1,1],'week3':[0,1,1,0,1]}",  # 65%
                "{'week1':[1,1,1,1,1],'week2':[1,1,1,1,1],'week3':[1,1,1,1,1]}",  # 100%
                "{'week1':[0,0,0,1,0],'week2':[1,0,0,0,0],'week3':[0,1,0,0,0]}",  # 20%
                "{'week1':[1,1,0,1,1],'week2':[1,1,1,0,1],'week3':[0,1,1,1,0]}",  # 73%
                "{'week1':[1,0,1,0,1],'week2':[0,1,0,1,0],'week3':[1,0,1,0,1]}"   # 53%
            ]
        }
        
        df = pd.DataFrame(data)
        df.to_csv('data/students.csv', index=False)
        print("✅ Created: data/students.csv with 5 demo students")
    
    @staticmethod
    def create_config_files():
        """Create configuration files"""
        # Main settings
        settings = {
            "system": {
                "check_interval_minutes": 60,
                "attendance_threshold": 75,
                "my_phone_number": "6388533230",
                "demo_student_number": "9369721511",
                "college_name": "ABC College",
                "faculty_name": "Mr. Sharma"
            },
            "whatsapp": {
                "demo_mode": True,
                "api_version": "v18.0",
                "access_token": "",
                "phone_number_id": "",
                "business_account_id": ""
            },
            "ollama": {
                "host": "http://localhost:11434",
                "models": {
                    "fast": "tinyllama",
                    "smart": "llama2", 
                    "creative": "mistral"
                }
            }
        }
        
        with open('config/settings.json', 'w') as f:
            json.dump(settings, f, indent=2)
        print("✅ Created: config/settings.json")
        
        # WhatsApp config
        whatsapp_config = {
            "access_token": "YOUR_ACCESS_TOKEN_HERE",
            "phone_number_id": "YOUR_PHONE_ID_HERE",
            "webhook_verify_token": "college_attendance_2024",
            "webhook_url": "https://your-server.com/webhook"
        }
        
        with open('config/whatsapp_config.json', 'w') as f:
            json.dump(whatsapp_config, f, indent=2)
        print("✅ Created: config/whatsapp_config.json")
    
    @staticmethod
    def create_template_files():
        """Create message template files"""
        # Student template
        student_template = """Hi {name},

📊 Attendance Alert:
Current: {attendance}%
Required: 75%

Days attended: {days_attended:.1f} out of {total_days}
Days needed to reach 75%: {days_needed}

Please attend regularly from tomorrow.
Contact: {my_number}

- {college_name}"""

        with open('templates/student_template.txt', 'w') as f:
            f.write(student_template)
        
        # Parent template (English version)
        parent_template = """Dear Parents,

Your {child_term} {name}'s attendance is {attendance}%.
College rules require minimum 75% attendance.

Please ensure regular attendance.
For more information: {my_number}

- College Administration"""
        
        with open('templates/parent_template.txt', 'w') as f:
            f.write(parent_template)
        
        print("✅ Created: templates/student_template.txt")
        print("✅ Created: templates/parent_template.txt")
    
    @staticmethod
    def create_database():
        """Create SQLite database with tables"""
        conn = sqlite3.connect('database/attendance.db')
        cursor = conn.cursor()
        
        # Students table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                roll_no INTEGER UNIQUE,
                name TEXT,
                gender TEXT,
                phone TEXT,
                father_phone TEXT,
                mother_phone TEXT,
                faculty_phone TEXT,
                class TEXT,
                attendance_data TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Alerts history
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS alerts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id INTEGER,
                alert_type TEXT,
                message TEXT,
                recipients TEXT,
                status TEXT,
                sent_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (student_id) REFERENCES students (id)
            )
        ''')
        
        # Agent memory
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS agent_memory (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                agent_name TEXT,
                action TEXT,
                details TEXT,
                student_id INTEGER,
                result TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Attendance patterns
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS patterns (
                student_id INTEGER PRIMARY KEY,
                low_attendance_count INTEGER DEFAULT 0,
                last_alert_date DATE,
                improvement_rate REAL,
                response_time_hours REAL,
                FOREIGN KEY (student_id) REFERENCES students (id)
            )
        ''')
        
        conn.commit()
        conn.close()
        print("✅ Created: database/attendance.db with 4 tables")
    
    @staticmethod
    def create_env_file():
        """Create .env file for environment variables"""
        env_content = """# Smart Attendance System Environment Variables

# System Settings
MY_PHONE_NUMBER=6388533230
ATTENDANCE_THRESHOLD=75
CHECK_INTERVAL=60

# WhatsApp API (Get from Meta Developers)
WHATSAPP_ACCESS_TOKEN=your_access_token_here
WHATSAPP_PHONE_NUMBER_ID=your_phone_number_id
WHATSAPP_BUSINESS_ACCOUNT_ID=your_business_account_id

# Ollama Settings
OLLAMA_HOST=http://localhost:11434
DEFAULT_MODEL=llama2

# Database
DATABASE_PATH=database/attendance.db

# Logging
LOG_LEVEL=INFO
LOG_FILE=logs/system.log
"""
        
        with open('.env', 'w') as f:
            f.write(env_content)
        print("✅ Created: .env file")

# ============================================================================
# LAYER 1: DATA AGENT
# ============================================================================

class DataAgent:
    """Layer 1: Data Storage and Management"""
    
    def __init__(self):
        self.csv_path = "data/students.csv"
        self.db_path = "database/attendance.db"
        self.load_config()
        
        # Auto-create if files don't exist
        if not os.path.exists(self.csv_path):
            AutoFileCreator.create_project_structure()
    
    def load_config(self):
        """Load configuration from settings.json"""
        try:
            with open('config/settings.json', 'r') as f:
                self.config = json.load(f)
        except:
            self.config = {
                "system": {
                    "attendance_threshold": 75,
                    "my_phone_number": "6388533230"
                }
            }
    
    def get_students(self):
        """Load all students from CSV"""
        if not os.path.exists(self.csv_path):
            return pd.DataFrame()
        
        df = pd.read_csv(self.csv_path)
        
        # Parse attendance data
        def parse_attendance(data):
            if isinstance(data, str):
                try:
                    return json.loads(data.replace("'", "\""))
                except:
                    return {}
            return data
        
        df['attendance_data'] = df['attendance_data'].apply(parse_attendance)
        return df
    
    def save_students(self, df):
        """Save students back to CSV"""
        df['attendance_data'] = df['attendance_data'].apply(json.dumps)
        df.to_csv(self.csv_path, index=False)
    
    def update_attendance(self, roll_no, day_status):
        """Update attendance for a student"""
        df = self.get_students()
        
        if df.empty or roll_no not in df['roll_no'].values:
            print(f"❌ Student with roll no {roll_no} not found")
            return False
        
        idx = df[df['roll_no'] == roll_no].index[0]
        attendance = df.at[idx, 'attendance_data']
        
        # Add to latest week
        if 'week3' in attendance:
            attendance['week1'] = attendance['week2']
            attendance['week2'] = attendance['week3']
            attendance['week3'] = [day_status]
        elif 'week2' in attendance:
            attendance['week3'] = [day_status]
        elif 'week1' in attendance:
            attendance['week2'] = [day_status]
        else:
            attendance['week1'] = [day_status]
        
        df.at[idx, 'attendance_data'] = attendance
        self.save_students(df)
        
        # Log to database
        self.log_to_db('attendance_update', roll_no, f"Updated: {day_status}")
        
        print(f"✅ Updated attendance for roll no {roll_no}")
        return True
    
    def calculate_attendance(self, attendance_data):
        """Calculate attendance percentage"""
        if not attendance_data:
            return 0
        
        total_days = 0
        present_days = 0
        
        for week_data in attendance_data.values():
            total_days += len(week_data)
            present_days += sum(week_data)
        
        return (present_days / total_days * 100) if total_days > 0 else 0
    
    def get_student(self, roll_no):
        """Get student by roll number"""
        df = self.get_students()
        student = df[df['roll_no'] == roll_no]
        
        if not student.empty:
            return student.iloc[0].to_dict()
        return None
    
    def log_to_db(self, action_type, student_id, details):
        """Log action to database"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO agent_memory (agent_name, action, student_id, details)
                VALUES (?, ?, ?, ?)
            ''', ('DataAgent', action_type, student_id, details))
            
            conn.commit()
            conn.close()
        except Exception as e:
            print(f"❌ Database logging failed: {e}")

# ============================================================================
# LAYER 2: OBSERVER AGENT
# ============================================================================

class ObserverAgent:
    """Layer 2: Continuous Monitoring Agent"""
    
    def __init__(self, data_agent):
        self.data_agent = data_agent
        self.threshold = data_agent.config['system']['attendance_threshold']
        self.check_count = 0
        self.llm_client = None
        
        if OLLAMA_AVAILABLE:
            try:
                self.llm_client = Client()
                print("✅ Ollama connected for Observer Agent")
            except:
                print("⚠️  Ollama not running. Using basic monitoring.")
    
    def start_monitoring(self):
        """Start continuous monitoring"""
        print(f"\n👀 Observer Agent Started")
        print(f"📊 Threshold: {self.threshold}%")
        print(f"⏰ Check interval: Every 1 hour")
        print("=" * 50)
        
        # Initial check
        self.check_all_students()
        
        # Schedule hourly checks
        schedule.every(1).hours.do(self.check_all_students)
        
        # Run in background thread
        def run_scheduler():
            while True:
                schedule.run_pending()
                time.sleep(1)
        
        monitor_thread = threading.Thread(target=run_scheduler, daemon=True)
        monitor_thread.start()
        
        return monitor_thread
    
    def check_all_students(self):
        """Check attendance of all students"""
        self.check_count += 1
        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        print(f"\n🔍 Check #{self.check_count} at {current_time}")
        print("-" * 40)
        
        df = self.data_agent.get_students()
        
        if df.empty:
            print("❌ No student data found")
            return []
        
        low_attendance_students = []
        
        for _, student in df.iterrows():
            attendance = self.data_agent.calculate_attendance(student['attendance_data'])
            
            if attendance < self.threshold:
                print(f"⚠️  {student['name']}: {attendance:.1f}% (Roll: {student['roll_no']})")
                
                # Analyze with LLM if available
                analysis = self.analyze_student(student, attendance)
                
                low_attendance_students.append({
                    'student': student.to_dict(),
                    'attendance': attendance,
                    'analysis': analysis,
                    'timestamp': current_time
                })
        
        if low_attendance_students:
            print(f"\n🚨 Found {len(low_attendance_students)} students with low attendance")
            
            # Pass to Brain Agent
            brain = BrainAgent(self.data_agent)
            decisions = brain.process_alerts(low_attendance_students)
            
            # Execute decisions
            for decision in decisions:
                self.execute_decision(decision)
        else:
            print("✅ All students have good attendance")
        
        return low_attendance_students
    
    def analyze_student(self, student, attendance):
        """Analyze student situation using LLM"""
        if not self.llm_client:
            return "Basic analysis: Attendance below threshold."
        
        try:
            prompt = f"""
            Analyze this student's attendance pattern:
            
            Name: {student['name']}
            Gender: {student['gender']}
            Class: {student['class']}
            Attendance: {attendance}%
            Required: {self.threshold}%
            Data: {student['attendance_data']}
            
            Provide brief analysis (2-3 lines):
            1. Pattern noticed
            2. Severity level
            3. Suggested approach
            """
            
            response = self.llm_client.generate(
                model="tinyllama",
                prompt=prompt,
                options={'temperature': 0.3, 'num_predict': 100}
            )
            
            return response['response'].strip()
            
        except Exception as e:
            return f"LLM analysis failed: {str(e)}"
    
    def execute_decision(self, decision):
        """Execute decision from Brain Agent"""
        print(f"\n🎯 Executing decision for {decision['student_name']}")
        print(f"   Action: {decision['action']}")
        print(f"   Recipients: {', '.join(decision['recipients'])}")
        
        # Here you would integrate with WhatsApp sender
        # For now, just log it
        self.data_agent.log_to_db(
            'alert_execution',
            decision['student_id'],
            f"Action: {decision['action']}, Recipients: {decision['recipients']}"
        )

# ============================================================================
# LAYER 3: BRAIN AGENT
# ============================================================================

class BrainAgent:
    """Layer 3: Intelligent Decision Making Agent"""
    
    def __init__(self, data_agent):
        self.data_agent = data_agent
        self.llm_client = None
        
        if OLLAMA_AVAILABLE:
            try:
                self.llm_client = Client()
            except:
                print("⚠️  Brain Agent: Ollama not available for decision making")
    
    def process_alerts(self, alerts):
        """Process alerts and make decisions"""
        print(f"\n🧠 Brain Agent processing {len(alerts)} alerts")
        
        decisions = []
        
        for alert in alerts:
            student = alert['student']
            attendance = alert['attendance']
            
            # Make decision
            decision = self.make_decision(student, attendance, alert['analysis'])
            decisions.append(decision)
            
            # Log decision
            self.data_agent.log_to_db(
                'brain_decision',
                student['roll_no'],
                f"Decision: {decision['action']} for {attendance}% attendance"
            )
        
        return decisions
    
    def make_decision(self, student, attendance, analysis):
        """Make intelligent decision using LLM"""
        # Calculate days needed
        total_days = sum(len(days) for days in student['attendance_data'].values())
        present_days = sum(sum(days) for days in student['attendance_data'].values())
        days_needed = self.calculate_days_needed(present_days, total_days)
        
        # Use LLM for decision if available
        if self.llm_client:
            try:
                prompt = f"""
                Decision needed for student with low attendance:
                
                Student: {student['name']} ({student['gender']})
                Class: {student['class']}
                Attendance: {attendance}%
                Days needed to reach 75%: {days_needed}
                Analysis: {analysis}
                
                Who should receive alert?
                Options: student, parents, faculty, all
                
                Provide JSON response:
                {{
                    "recipients": ["student", "parents"],
                    "urgency": "high/medium/low",
                    "message_type": "warning/reminder/strict",
                    "reason": "brief explanation"
                }}
                """
                
                response = self.llm_client.generate(
                    model="llama2",
                    prompt=prompt,
                    options={'temperature': 0.2, 'num_predict': 150}
                )
                
                # Parse JSON from response
                import re
                json_match = re.search(r'\{.*\}', response['response'], re.DOTALL)
                
                if json_match:
                    llm_decision = json.loads(json_match.group())
                    recipients = llm_decision.get('recipients', ['student'])
                else:
                    recipients = ['student', 'parents']
                    
            except:
                recipients = ['student', 'parents']
        else:
            # Default decision logic
            if attendance < 50:
                recipients = ['student', 'parents', 'faculty']
            elif attendance < 65:
                recipients = ['student', 'parents']
            else:
                recipients = ['student']
        
        decision = {
            'student_id': student['roll_no'],
            'student_name': student['name'],
            'attendance': attendance,
            'days_needed': days_needed,
            'recipients': recipients,
            'action': f"Send WhatsApp alert to {', '.join(recipients)}",
            'timestamp': datetime.now().isoformat()
        }
        
        return decision
    
    def calculate_days_needed(self, present_days, total_days):
        """Calculate days needed to reach 75%"""
        if present_days / total_days >= 0.75:
            return 0
        
        days_needed = (0.75 * total_days - present_days) / 0.25
        return max(0, int(days_needed) + 1)

# ============================================================================
# LAYER 4: MEMORY AGENT
# ============================================================================

class MemoryAgent:
    """Layer 4: Learning and Memory Agent"""
    
    def __init__(self, data_agent):
        self.data_agent = data_agent
        self.db_path = data_agent.db_path
    
    def analyze_history(self):
        """Analyze historical data and learn patterns"""
        print(f"\n💾 Memory Agent analyzing history at {datetime.now()}")
        
        try:
            conn = sqlite3.connect(self.db_path)
            
            # Get alert statistics
            query = """
            SELECT 
                student_id,
                COUNT(*) as alert_count,
                MIN(created_at) as first_alert,
                MAX(created_at) as last_alert
            FROM agent_memory 
            WHERE action LIKE '%alert%' OR action LIKE '%decision%'
            GROUP BY student_id
            ORDER BY alert_count DESC
            """
            
            df = pd.read_sql_query(query, conn)
            
            if not df.empty:
                print("\n📈 Alert Statistics:")
                print("-" * 40)
                
                for _, row in df.iterrows():
                    student = self.data_agent.get_student(row['student_id'])
                    if student:
                        print(f"{student['name']}: {row['alert_count']} alerts")
                
                # Save insights
                self.save_insights(df)
            
            conn.close()
            
        except Exception as e:
            print(f"❌ Memory analysis failed: {e}")
    
    def save_insights(self, stats_df):
        """Save learned insights"""
        insights = {
            'total_students_analyzed': len(stats_df),
            'most_alerts': int(stats_df['alert_count'].max()) if not stats_df.empty else 0,
            'average_alerts': float(stats_df['alert_count'].mean()) if not stats_df.empty else 0,
            'analysis_date': datetime.now().isoformat()
        }
        
        # Save to file
        insights_file = 'logs/insights.json'
        
        all_insights = []
        if os.path.exists(insights_file):
            with open(insights_file, 'r') as f:
                all_insights = json.load(f)
        
        all_insights.append(insights)
        
        with open(insights_file, 'w') as f:
            json.dump(all_insights, f, indent=2)
        
        print(f"✅ Insights saved to {insights_file}")
    
    def get_student_history(self, roll_no):
        """Get complete history for a student"""
        try:
            conn = sqlite3.connect(self.db_path)
            
            query = """
            SELECT * FROM agent_memory 
            WHERE student_id = ? 
            ORDER BY created_at DESC 
            LIMIT 10
            """
            
            cursor = conn.cursor()
            cursor.execute(query, (roll_no,))
            history = cursor.fetchall()
            
            conn.close()
            
            return history
            
        except Exception as e:
            print(f"❌ Failed to get history: {e}")
            return []

# ============================================================================
# WHATSAPP INTEGRATION
# ============================================================================

class WhatsAppFreeSender:
    """Free WhatsApp message sender using Meta API (Demo Mode)"""
    
    def __init__(self):
        self.my_number = "6388533230"
        self.demo_mode = True
        
        # Load config
        try:
            with open('config/settings.json', 'r') as f:
                config = json.load(f)
                self.my_number = config['system']['my_phone_number']
                self.demo_mode = config['whatsapp']['demo_mode']
        except:
            pass
    
    def send_message(self, to_number, message, recipient_type="student"):
        """Send WhatsApp message"""
        
        if self.demo_mode:
            # Demo mode - show what would be sent
            print(f"\n{'='*60}")
            print(f"📱 WHATSAPP DEMO MODE")
            print(f"{'='*60}")
            print(f"From: {self.my_number}")
            print(f"To: {to_number} ({recipient_type})")
            print(f"Time: {datetime.now().strftime('%H:%M:%S')}")
            print(f"Message ({len(message)} chars):")
            print("-" * 40)
            print(message)
            print("-" * 40)
            
            # Simulate sending delay
            time.sleep(1)
            
            return {
                'status': 'demo_success',
                'message_id': f"demo_{int(time.time())}",
                'recipient': to_number,
                'length': len(message)
            }
        
        else:
            # Real WhatsApp API implementation
            return self.send_real_whatsapp(to_number, message)
    
    def send_real_whatsapp(self, to_number, message):
        """Send real WhatsApp using Meta API"""
        try:
            # Load WhatsApp config
            with open('config/whatsapp_config.json', 'r') as f:
                config = json.load(f)
            
            access_token = config['access_token']
            phone_number_id = config['phone_number_id']
            
            if not access_token or access_token == "YOUR_ACCESS_TOKEN_HERE":
                print("❌ WhatsApp not configured. Running in demo mode.")
                return self.send_message(to_number, message)  # Fallback to demo
            
            url = f"https://graph.facebook.com/v18.0/{phone_number_id}/messages"
            
            headers = {
                "Authorization": f"Bearer {access_token}",
                "Content-Type": "application/json"
            }
            
            data = {
                "messaging_product": "whatsapp",
                "to": to_number,
                "type": "text",
                "text": {"body": message}
            }
            
            if REQUESTS_AVAILABLE:
                response = requests.post(url, headers=headers, json=data)
                
                if response.status_code == 200:
                    print(f"✅ WhatsApp sent to {to_number}")
                    return response.json()
                else:
                    print(f"❌ WhatsApp failed: {response.text}")
                    return {"error": response.text}
            else:
                print("❌ Requests library not available")
                return {"error": "Requests library missing"}
                
        except Exception as e:
            print(f"❌ WhatsApp error: {e}")
            return {"error": str(e)}
    
    def generate_student_message(self, student_data, attendance):
        """Generate personalized message for student"""
        
        # Calculate days needed
        attendance_data = student_data['attendance_data']
        total_days = sum(len(days) for days in attendance_data.values())
        present_days = sum(sum(days) for days in attendance_data.values())
        days_needed = max(0, int((0.75 * total_days - present_days) / 0.25) + 1)
        
        # Read template
        try:
            with open('templates/student_template.txt', 'r') as f:
                template = f.read()
        except:
            template = """Hi {name},

📊 Attendance Alert:
Current: {attendance}%
Required: 75%

Days attended: {days_attended:.1f} out of {total_days}
Days needed to reach 75%: {days_needed}

Please attend regularly from tomorrow.
Contact: {my_number}

- College Administration"""
        
        message = template.format(
            name=student_data['name'],
            attendance=f"{attendance:.1f}",
            days_attended=present_days,
            total_days=total_days,
            days_needed=days_needed,
            my_number=self.my_number,
            college_name="ABC College"
        )
        
        return message
    
    def generate_parent_message(self, student_data, attendance):
        """Generate message for parents"""
        
        gender = student_data['gender']
        child_term = "daughter" if gender == 'F' else "son"
        
        try:
            with open('templates/parent_template.txt', 'r') as f:
                template = f.read()
        except:
            template = """Dear Parents,

Your {child_term} {name}'s attendance is {attendance}%.
College rules require minimum 75% attendance.

Please ensure regular attendance.
For more information: {my_number}

- College Administration"""
        
        message = template.format(
            child_term=child_term,
            name=student_data['name'],
            attendance=f"{attendance:.1f}",
            my_number=self.my_number
        )
        
        return message

# ============================================================================
# MAIN ORCHESTRATOR
# ============================================================================

class SmartAttendanceSystem:
    """Main orchestrator that runs the complete system"""
    
    def __init__(self):
        print("\n" + "="*60)
        print("🤖 SMART ATTENDANCE MONITORING SYSTEM")
        print("="*60)
        print(f"📱 Your Number: 6388533230")
        print(f"🎯 Demo Student: 9369721511 (Rahul Sharma)")
        print(f"📊 Threshold: 75% attendance")
        print("="*60)
        
        # Auto-create files on first run
        if not os.path.exists("data/students.csv"):
            print("\n📁 First run detected. Creating project structure...")
            AutoFileCreator.create_project_structure()
        
        # Initialize all agents
        self.data_agent = DataAgent()
        self.observer = ObserverAgent(self.data_agent)
        self.brain = BrainAgent(self.data_agent)
        self.memory = MemoryAgent(self.data_agent)
        self.whatsapp = WhatsAppFreeSender()
        
        # System state
        self.running = False
        self.monitor_thread = None
        
    def start_system(self):
        """Start the complete system"""
        self.running = True
        
        print("\n🚀 Starting all agents...")
        
        # Start observer in background
        self.monitor_thread = self.observer.start_monitoring()
        
        # Start memory analysis on schedule
        self.start_memory_learning()
        
        print("\n🌈 SYSTEM STATUS: RUNNING")
        print("Agents Active:")
        print("  👀 Observer Agent - Monitoring every hour")
        print("  🧠 Brain Agent - Ready for decisions")
        print("  💾 Memory Agent - Learning from history")
        print("  📱 WhatsApp - Demo mode")
        print("\nPress Ctrl+C to stop")
        
        try:
            # Keep main thread alive
            while self.running:
                time.sleep(1)
        except KeyboardInterrupt:
            self.stop_system()
    
    def start_memory_learning(self):
        """Start memory learning schedule"""
        # Analyze history every 6 hours
        schedule.every(6).hours.do(self.memory.analyze_history)
        
        # Initial analysis
        threading.Thread(target=self.memory.analyze_history, daemon=True).start()
    
    def stop_system(self):
        """Stop the system gracefully"""
        print("\n🛑 Stopping system...")
        self.running = False
        time.sleep(2)
        print("✅ System stopped")
    
    def demo_mode(self):
        """Run interactive demo mode"""
        while True:
            print("\n" + "="*60)
            print("🎮 INTERACTIVE DEMO MODE")
            print("="*60)
            print("1. Check all students attendance")
            print("2. Send test message to Rahul (9369721511)")
            print("3. Update attendance (mark absent)")
            print("4. View student data")
            print("5. Run continuous monitoring")
            print("6. Setup WhatsApp API")
            print("7. Exit")
            
            choice = input("\nSelect option (1-7): ").strip()
            
            if choice == "1":
                self.check_students()
            elif choice == "2":
                self.send_demo_message()
            elif choice == "3":
                self.update_attendance_demo()
            elif choice == "4":
                self.view_student_data()
            elif choice == "5":
                self.start_system()
            elif choice == "6":
                self.setup_whatsapp_api()
            elif choice == "7":
                print("👋 Exiting demo...")
                break
            else:
                print("❌ Invalid option")
    
    def check_students(self):
        """Check attendance of all students"""
        print("\n🔍 Checking all students...")
        self.observer.check_all_students()
    
    def send_demo_message(self):
        """Send demo WhatsApp message"""
        print("\n📱 Sending demo WhatsApp message...")
        
        # Get demo student
        student = self.data_agent.get_student(101)  # Rahul Sharma
        
        if student:
            attendance = self.data_agent.calculate_attendance(student['attendance_data'])
            
            print(f"\n💬 Generating message for {student['name']}...")
            print(f"📊 Attendance: {attendance:.1f}%")
            
            # Generate message
            message = self.whatsapp.generate_student_message(student, attendance)
            
            print(f"\n📝 Message Preview:")
            print("-" * 40)
            print(message)
            print("-" * 40)
            
            # Send message
            confirm = input("\nSend this message? (yes/no): ").lower()
            
            if confirm == 'yes':
                result = self.whatsapp.send_message(
                    student['phone'],
                    message,
                    "student"
                )
                
                if result.get('status') == 'demo_success':
                    print("✅ Demo message prepared (Would send in real mode)")
                    print(f"📱 To: {student['phone']}")
                    print(f"📦 Message ID: {result.get('message_id')}")
                
                # Also send to parents
                parent_msg = self.whatsapp.generate_parent_message(student, attendance)
                print(f"\n📤 Also would send to parents:")
                print(f"   👨 Father: {student['father_phone']}")
                print(f"   👩 Mother: {student['mother_phone']}")
            else:
                print("❌ Message not sent")
        else:
            print("❌ Demo student not found")
    
    def update_attendance_demo(self):
        """Demo: Update attendance for a student"""
        print("\n📝 Update Attendance Demo")
        
        roll_no = input("Enter roll number (101-105): ").strip()
        
        try:
            roll_no = int(roll_no)
            
            if roll_no < 101 or roll_no > 105:
                print("❌ Invalid roll number. Use 101-105 for demo.")
                return
            
            print("\nSelect status:")
            print("1. Present (1)")
            print("2. Absent (0)")
            
            status_choice = input("Choice (1/2): ").strip()
            
            if status_choice == "1":
                status = 1
                status_text = "Present"
            elif status_choice == "2":
                status = 0
                status_text = "Absent"
            else:
                print("❌ Invalid choice")
                return
            
            # Update attendance
            success = self.data_agent.update_attendance(roll_no, status)
            
            if success:
                print(f"✅ Marked {status_text} for roll no {roll_no}")
                
                # Check new attendance
                student = self.data_agent.get_student(roll_no)
                if student:
                    new_attendance = self.data_agent.calculate_attendance(student['attendance_data'])
                    print(f"📊 New attendance: {new_attendance:.1f}%")
                    
                    # Check if below threshold
                    if new_attendance < 75:
                        print("⚠️  Below threshold! Would trigger alert...")
        
        except ValueError:
            print("❌ Please enter a valid number")
    
    def view_student_data(self):
        """View all student data"""
        print("\n📊 STUDENT DATA")
        print("="*60)
        
        df = self.data_agent.get_students()
        
        if df.empty:
            print("❌ No student data")
            return
        
        for _, student in df.iterrows():
            attendance = self.data_agent.calculate_attendance(student['attendance_data'])
            
            print(f"\n👤 {student['name']} (Roll: {student['roll_no']})")
            print(f"   📱 Phone: {student['phone']}")
            print(f"   👨 Father: {student['father_phone']}")
            print(f"   👩 Mother: {student['mother_phone']}")
            print(f"   📊 Attendance: {attendance:.1f}%")
            print(f"   📚 Class: {student['class']}")
            
            if attendance < 75:
                print(f"   ⚠️  Below 75% threshold!")
    
    def setup_whatsapp_api(self):
        """Guide user through WhatsApp API setup"""
        print("\n" + "="*60)
        print("📱 WHATSAPP BUSINESS API SETUP")
        print("="*60)
        
        print("\n✅ STEP 1: Create Meta Developer Account")
        print("   Go to: https://developers.facebook.com")
        print("   Create free developer account")
        
        print("\n✅ STEP 2: Create Business App")
        print("   Click 'Create App' → Select 'Business'")
        print("   Enter app name: 'College Attendance'")
        
        print("\n✅ STEP 3: Add WhatsApp Product")
        print("   In app dashboard, click 'Add Product'")
        print("   Select 'WhatsApp' → Click 'Set Up'")
        
        print("\n✅ STEP 4: Get Test Phone Number")
        print("   In WhatsApp settings, click 'API Setup'")
        print("   Request test phone number (free)")
        
        print("\n✅ STEP 5: Get Access Token")
        print("   Click 'Generate access token'")
        print("   Copy token (starts with EAA...)")
        
        print("\n✅ STEP 6: Update Config File")
        print("   Edit: config/whatsapp_config.json")
        print("   Add your access token and phone number ID")
        
        print("\n✅ STEP 7: Enable Real Mode")
        print("   Edit: config/settings.json")
        print("   Change: \"demo_mode\": false")
        
        print("\n🎉 After setup, restart system for real WhatsApp!")
        
        input("\nPress Enter to continue...")

# ============================================================================
# MAIN EXECUTION
# ============================================================================

def main():
    """Main entry point"""
    
    print("\n" + "="*60)
    print("🎯 SMART ATTENDANCE SYSTEM - ALL IN ONE FILE")
    print("="*60)
    print("\nThis file contains everything you need:")
    print("✅ 4-Layer AI Agent System")
    print("✅ Auto-creates all files on first run")
    print("✅ WhatsApp Integration (Demo + Real)")
    print("✅ Continuous Monitoring")
    print("✅ LLM-powered messaging")
    print("✅ SQLite Database")
    print("="*60)
    
    # Check for Ollama
    if not OLLAMA_AVAILABLE:
        print("\n⚠️  Install Ollama for full AI features:")
        print("   1. Install: pip install ollama")
        print("   2. Download models: ollama pull llama2")
        print("   3. Start server: ollama serve")
    
    # Create system
    system = SmartAttendanceSystem()
    
    # Ask for mode
    print("\nSelect mode:")
    print("1. Interactive Demo Mode (Recommended)")
    print("2. Run Continuous Monitoring")
    print("3. Quick Check (One-time)")
    
    choice = input("\nYour choice (1/2/3): ").strip()
    
    if choice == "1":
        system.demo_mode()
    elif choice == "2":
        system.start_system()
    elif choice == "3":
        system.check_students()
        input("\nPress Enter to exit...")
    else:
        print("❌ Invalid choice. Starting demo mode...")
        system.demo_mode()

if __name__ == "__main__":
    main()