import requests
import sys
import json
from datetime import datetime

class CyberWiseAPITester:
    def __init__(self, base_url="https://cyber-wise-learn.preview.emergentagent.com"):
        self.base_url = base_url + "/api"
        self.token = None
        self.tests_run = 0
        self.tests_passed = 0
        self.user_id = None

    def run_test(self, name, method, endpoint, expected_status, data=None, params=None):
        """Run a single API test"""
        url = f"{self.base_url}/{endpoint}"
        headers = {'Content-Type': 'application/json'}
        if self.token:
            headers['Authorization'] = f'Bearer {self.token}'

        self.tests_run += 1
        print(f"\n🔍 Testing {name}...")
        
        try:
            if method == 'GET':
                response = requests.get(url, headers=headers, params=params)
            elif method == 'POST':
                if endpoint == 'auth/login':
                    # Special handling for OAuth2PasswordRequestForm
                    response = requests.post(url, data=data, headers={'Content-Type': 'application/x-www-form-urlencoded'})
                else:
                    response = requests.post(url, json=data, headers=headers)
            elif method == 'PUT':
                response = requests.put(url, json=data, headers=headers)
            elif method == 'DELETE':
                response = requests.delete(url, headers=headers)

            success = response.status_code == expected_status
            if success:
                self.tests_passed += 1
                print(f"✅ Passed - Status: {response.status_code}")
                try:
                    return success, response.json()
                except:
                    return success, {}
            else:
                print(f"❌ Failed - Expected {expected_status}, got {response.status_code}")
                try:
                    print(f"Response: {response.text}")
                except:
                    pass
                return False, {}

        except Exception as e:
            print(f"❌ Failed - Error: {str(e)}")
            return False, {}

    def test_root_endpoint(self):
        """Test root endpoint"""
        try:
            response = requests.get(self.base_url.replace('/api', ''))
            self.tests_run += 1
            if response.status_code == 200:
                self.tests_passed += 1
                print("✅ Root endpoint working")
                return True
            else:
                print(f"❌ Root endpoint failed - Status: {response.status_code}")
                return False
        except Exception as e:
            print(f"❌ Root endpoint failed - Error: {str(e)}")
            return False

    def test_registration(self, username, email, password):
        """Test user registration"""
        success, response = self.run_test(
            "User Registration",
            "POST",
            "auth/register",
            200,
            data={"username": username, "email": email, "password": password}
        )
        if success and 'access_token' in response:
            self.token = response['access_token']
            self.user_id = response.get('user', {}).get('id')
            print(f"📝 Registered user: {username}")
            return True
        return False

    def test_login(self, username, password):
        """Test user login"""
        success, response = self.run_test(
            "User Login",
            "POST",
            "auth/login",
            200,
            data={"username": username, "password": password}
        )
        if success and 'access_token' in response:
            self.token = response['access_token']
            self.user_id = response.get('user', {}).get('id')
            print(f"🔐 Logged in user: {username}")
            return True
        return False

    def test_get_me(self):
        """Test get current user endpoint"""
        success, response = self.run_test(
            "Get Current User",
            "GET",
            "auth/me",
            200
        )
        return success

    def test_chat(self, message):
        """Test chat endpoint"""
        success, response = self.run_test(
            "Chat Message",
            "POST",
            "chat",
            200,
            data={"message": message}
        )
        if success and 'response' in response and 'intent' in response:
            print(f"💬 Bot response: {response.get('response', '')[:50]}...")
            print(f"🎯 Intent detected: {response.get('intent')}")
            return True
        return False

    def test_chat_history(self):
        """Test chat history endpoint"""
        success, response = self.run_test(
            "Chat History",
            "GET",
            "chat/history",
            200
        )
        if success and 'messages' in response:
            print(f"📜 Found {len(response['messages'])} chat messages")
            return True
        return False

    def test_get_topics(self):
        """Test get topics endpoint"""
        success, response = self.run_test(
            "Get Topics",
            "GET",
            "topics",
            200
        )
        if success and 'topics' in response:
            topics = response['topics']
            print(f"📚 Found {len(topics)} topics")
            for topic in topics:
                print(f"   - {topic.get('title', 'Unknown')}")
            return True, topics
        return False, []

    def test_quiz_start(self, topic):
        """Test quiz start endpoint"""
        success, response = self.run_test(
            f"Start Quiz - {topic}",
            "POST",
            "quiz/start",
            200,
            data={"topic": topic}
        )
        if success and 'first_question' in response:
            print(f"🧩 Quiz started: {response.get('title', 'Unknown')}")
            print(f"❓ First question: {response['first_question'].get('question', '')[:50]}...")
            return True, response
        return False, {}

    def test_quiz_answer(self, topic, question_id, answer):
        """Test quiz answer endpoint"""
        success, response = self.run_test(
            f"Submit Quiz Answer - {topic}",
            "POST",
            "quiz/answer",
            200,
            data={"topic": topic, "question_id": question_id, "answer": answer}
        )
        if success:
            correct = response.get('correct', False)
            print(f"{'✅' if correct else '❌'} Answer was {'correct' if correct else 'incorrect'}")
            return True, response
        return False, {}

    def test_quiz_complete(self, topic, score, total):
        """Test quiz complete endpoint"""
        success, response = self.run_test(
            f"Complete Quiz - {topic}",
            "POST",
            "quiz/complete",
            200,
            params={"topic": topic, "score": score, "total": total}
        )
        if success:
            print(f"🏆 Quiz completed with score: {score}/{total}")
            return True
        return False

    def test_user_progress(self):
        """Test user progress endpoint"""
        success, response = self.run_test(
            "Get User Progress",
            "GET",
            "user/progress",
            200
        )
        if success:
            progress = response.get('learning_progress', [])
            quiz_attempts = response.get('quiz_attempts', [])
            print(f"📊 Learning progress: {len(progress)} topics")
            print(f"🎯 Quiz attempts: {len(quiz_attempts)}")
            return True
        return False

    def test_user_stats(self):
        """Test user stats endpoint"""
        success, response = self.run_test(
            "Get User Stats",
            "GET",
            "user/stats",
            200
        )
        if success:
            stats = response
            print(f"📈 Total messages: {stats.get('total_messages', 0)}")
            print(f"🏅 Total quizzes: {stats.get('total_quizzes', 0)}")
            print(f"📊 Average score: {stats.get('average_score', 0)}%")
            print(f"✅ Completed topics: {stats.get('completed_topics', 0)}/{stats.get('total_topics', 4)}")
            return True
        return False

def main():
    print("🚀 Starting CyberWise API Testing...")
    
    tester = CyberWiseAPITester()
    test_user = f"testuser_{datetime.now().strftime('%H%M%S')}"
    test_email = f"test_{datetime.now().strftime('%H%M%S')}@example.com"
    test_password = "TestPass123!"

    # Test root endpoint first
    print("\n" + "="*50)
    print("TESTING BASIC CONNECTIVITY")
    print("="*50)
    tester.test_root_endpoint()

    # Test authentication endpoints
    print("\n" + "="*50)
    print("TESTING AUTHENTICATION")
    print("="*50)
    
    if not tester.test_registration(test_user, test_email, test_password):
        print("❌ Registration failed, stopping tests")
        return 1

    # Test login with new credentials
    tester.token = None  # Clear token to test login
    if not tester.test_login(test_user, test_password):
        print("❌ Login failed, stopping tests")
        return 1

    if not tester.test_get_me():
        print("❌ Get current user failed")

    # Test chat functionality
    print("\n" + "="*50)
    print("TESTING CHAT FUNCTIONALITY")
    print("="*50)
    
    chat_messages = [
        "Hello",
        "What is phishing?",
        "How to create strong passwords?",
        "Tell me about safe downloads"
    ]
    
    for message in chat_messages:
        tester.test_chat(message)
    
    tester.test_chat_history()

    # Test topics and quiz functionality
    print("\n" + "="*50)
    print("TESTING QUIZ FUNCTIONALITY")
    print("="*50)
    
    topics_success, topics = tester.test_get_topics()
    if topics_success and topics:
        # Test quiz with first topic
        first_topic = topics[0]['id']
        quiz_success, quiz_data = tester.test_quiz_start(first_topic)
        
        if quiz_success:
            # Answer first question (always select option 0)
            first_question = quiz_data['first_question']
            answer_success, answer_data = tester.test_quiz_answer(
                first_topic, 
                first_question['id'], 
                0  # Always select first option
            )
            
            if answer_success:
                # Complete quiz
                tester.test_quiz_complete(first_topic, 1, quiz_data['total_questions'])

    # Test progress and stats
    print("\n" + "="*50)
    print("TESTING USER PROGRESS & STATS")
    print("="*50)
    
    tester.test_user_progress()
    tester.test_user_stats()

    # Print final results
    print("\n" + "="*50)
    print("TEST SUMMARY")
    print("="*50)
    print(f"📊 Tests passed: {tester.tests_passed}/{tester.tests_run}")
    success_rate = (tester.tests_passed / tester.tests_run) * 100 if tester.tests_run > 0 else 0
    print(f"✨ Success rate: {success_rate:.1f}%")
    
    if success_rate >= 80:
        print("🎉 Backend API tests mostly successful!")
        return 0
    else:
        print("⚠️ Backend API tests had significant issues")
        return 1

if __name__ == "__main__":
    sys.exit(main())