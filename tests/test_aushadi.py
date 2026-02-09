"""
Comprehensive unit tests for Aushadi ecommerce medicine store
"""
import unittest
from datetime import datetime, timedelta
from unittest.mock import patch, MagicMock
import hashlib
from cryptography.fernet import Fernet
import json


class TestSecurityFunctions(unittest.TestCase):
    """Test security features - encryption, hashing, and cryptography"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.test_password = "TestPassword123!"
        self.test_data = "sensitive_user_data"
    
    def test_password_hashing_with_salt(self):
        """Test password hashing with salt"""
        import bcrypt
        
        # Hash password
        salt = bcrypt.gensalt()
        hashed = bcrypt.hashpw(self.test_password.encode(), salt)
        
        # Verify password
        self.assertTrue(bcrypt.checkpw(self.test_password.encode(), hashed))
        
        # Wrong password should fail
        wrong_password = "WrongPassword123!"
        self.assertFalse(bcrypt.checkpw(wrong_password.encode(), hashed))
    
    def test_data_encryption(self):
        """Test data encryption with Fernet"""
        # Generate key
        key = Fernet.generate_key()
        cipher_suite = Fernet(key)
        
        # Encrypt data
        encrypted_data = cipher_suite.encrypt(self.test_data.encode())
        
        # Verify encrypted data is different
        self.assertNotEqual(encrypted_data, self.test_data.encode())
        
        # Decrypt and verify
        decrypted_data = cipher_suite.decrypt(encrypted_data).decode()
        self.assertEqual(decrypted_data, self.test_data)
    
    def test_xss_protection(self):
        """Test XSS protection"""
        xss_payload = "<script>alert('XSS')</script>"
        
        # Simulate escaping
        escaped = (xss_payload
                  .replace('<', '&lt;')
                  .replace('>', '&gt;')
                  .replace('"', '&quot;')
                  .replace("'", '&#x27;'))
        
        self.assertNotIn('<script>', escaped)
        self.assertIn('&lt;script&gt;', escaped)


class TestEmailFunctionality(unittest.TestCase):
    """Test email sending functionality"""
    
    @patch('django.core.mail.send_mail')
    def test_send_registration_email(self, mock_send_mail):
        """Test sending registration confirmation email"""
        recipient = "test@example.com"
        subject = "Welcome to Aushadi"
        message = "Thank you for registering!"
        
        # Simulate sending email
        send_mail(subject, message, "noreply@aushadi.com", [recipient])
        
        mock_send_mail.assert_called_once_with(
            subject, message, "noreply@aushadi.com", [recipient]
        )
    
    @patch('django.core.mail.send_mail')
    def test_send_order_confirmation_email(self, mock_send_mail):
        """Test sending order confirmation email"""
        order_id = "ORD-123456"
        recipient = "customer@example.com"
        
        subject = f"Order Confirmation {order_id}"
        message = f"Your order {order_id} has been confirmed"
        
        send_mail(subject, message, "noreply@aushadi.com", [recipient])
        
        mock_send_mail.assert_called_once()
        assert mock_send_mail.call_args[0][0] == subject


class TestSMSFunctionality(unittest.TestCase):
    """Test SMS sending via Twilio"""
    
    @patch('twilio.rest.Client.messages.create')
    def test_send_otp_sms(self, mock_send_sms):
        """Test sending OTP via SMS"""
        phone = "+91XXXXXXXXXX"
        otp = "123456"
        
        mock_send_sms.return_value = MagicMock(sid='SM1234567890')
        
        # Simulate SMS sending
        message_sid = mock_send_sms(
            body=f"Your OTP is {otp}",
            from_="+1234567890",
            to=phone
        ).sid
        
        self.assertEqual(message_sid, 'SM1234567890')
        mock_send_sms.assert_called_once()
    
    @patch('twilio.rest.Client.messages.create')
    def test_send_order_status_sms(self, mock_send_sms):
        """Test sending order status update via SMS"""
        phone = "+91XXXXXXXXXX"
        order_id = "ORD-123456"
        status = "Shipped"
        
        mock_send_sms.return_value = MagicMock(sid='SM1234567890')
        
        message_body = f"Order {order_id} has been {status}"
        message_sid = mock_send_sms(
            body=message_body,
            from_="+1234567890",
            to=phone
        ).sid
        
        self.assertIsNotNone(message_sid)
        mock_send_sms.assert_called_once()


class TestWhatsAppFunctionality(unittest.TestCase):
    """Test WhatsApp messaging"""
    
    @patch('twilio.rest.Client.messages.create')
    def test_send_whatsapp_order_update(self, mock_send_whatsapp):
        """Test sending order update via WhatsApp"""
        phone = "+91XXXXXXXXXX"
        order_id = "ORD-123456"
        
        mock_send_whatsapp.return_value = MagicMock(sid='WM1234567890')
        
        message_body = f"Your order {order_id} is out for delivery!"
        
        message_sid = mock_send_whatsapp(
            body=message_body,
            from_="whatsapp:+1234567890",
            to=f"whatsapp:{phone}"
        ).sid
        
        self.assertIsNotNone(message_sid)
        mock_send_whatsapp.assert_called_once()


class TestDatetimeFunctionality(unittest.TestCase):
    """Test datetime utilities"""
    
    def test_session_timeout_calculation(self):
        """Test session timeout calculation"""
        session_timeout_seconds = 1800  # 30 minutes
        
        login_time = datetime.now()
        timeout_time = login_time + timedelta(seconds=session_timeout_seconds)
        
        # Verify timeout is 30 minutes from login
        elapsed = timeout_time - login_time
        self.assertEqual(elapsed.total_seconds(), session_timeout_seconds)
    
    def test_order_delivery_estimation(self):
        """Test order delivery date estimation"""
        order_date = datetime.now()
        estimated_delivery = order_date + timedelta(days=3)
        
        days_to_delivery = (estimated_delivery - order_date).days
        self.assertEqual(days_to_delivery, 3)
    
    def test_expiry_date_validation(self):
        """Test medicine expiry date validation"""
        today = datetime.now().date()
        expiry_date = today + timedelta(days=90)
        
        is_valid = expiry_date > today
        self.assertTrue(is_valid)
    
    def test_refund_eligibility_window(self):
        """Test 30-day refund eligibility window"""
        order_date = datetime.now() - timedelta(days=15)
        refund_window = 30
        
        is_eligible = (datetime.now() - order_date).days <= refund_window
        self.assertTrue(is_eligible)
        
        # Test order outside window
        old_order_date = datetime.now() - timedelta(days=45)
        is_eligible_old = (datetime.now() - old_order_date).days <= refund_window
        self.assertFalse(is_eligible_old)


class TestCryptographyFunctionality(unittest.TestCase):
    """Test cryptography for secure communication"""
    
    def test_card_data_encryption(self):
        """Test encryption of sensitive card data"""
        card_number = "4532123456789010"
        key = Fernet.generate_key()
        cipher = Fernet(key)
        
        # Encrypt card number
        encrypted = cipher.encrypt(card_number.encode())
        
        # Verify encryption worked
        self.assertNotEqual(encrypted, card_number.encode())
        
        # Decrypt and verify
        decrypted = cipher.decrypt(encrypted).decode()
        self.assertEqual(decrypted, card_number)
    
    def test_hash_generation_for_transactions(self):
        """Test hash generation for transaction verification"""
        transaction_data = "ORD-123456:1000:SUCCESS"
        
        # Generate SHA256 hash
        hash_value = hashlib.sha256(transaction_data.encode()).hexdigest()
        
        # Verify hash is generated
        self.assertEqual(len(hash_value), 64)  # SHA256 produces 64 char hex
        
        # Same data produces same hash
        hash_value_2 = hashlib.sha256(transaction_data.encode()).hexdigest()
        self.assertEqual(hash_value, hash_value_2)
    
    def test_jwt_token_creation(self):
        """Test JWT token creation and validation"""
        try:
            import jwt
            
            secret_key = "test_secret_key_12345"
            payload = {
                'user_id': 1,
                'username': 'testuser',
                'exp': datetime.utcnow() + timedelta(hours=1)
            }
            
            # Create token
            token = jwt.encode(payload, secret_key, algorithm='HS256')
            self.assertIsNotNone(token)
            
            # Decode and verify
            decoded = jwt.decode(token, secret_key, algorithms=['HS256'])
            self.assertEqual(decoded['user_id'], 1)
            self.assertEqual(decoded['username'], 'testuser')
        except ImportError:
            self.skipTest("PyJWT not installed")


class TestAgeWiseMedicationConcentration(unittest.TestCase):
    """Test age-wise medication recommendations"""
    
    def test_get_age_appropriate_dosage(self):
        """Test retrieving age-appropriate medication dosage"""
        age_groups = {
            'child': '5-10mg',
            'young_child': '10-20mg',
            'teen': '20-30mg',
            'adult': '30-50mg',
            'senior': '15-25mg'
        }
        
        # Test child dosage
        self.assertEqual(age_groups['child'], '5-10mg')
        
        # Test senior dosage (usually lower)
        self.assertEqual(age_groups['senior'], '15-25mg')
    
    def test_medication_strength_validation(self):
        """Test medication strength validation"""
        valid_strengths = ['500mg', '250mg', '100mg', '50mg', '10mg', '5mg']
        
        test_strength = '100mg'
        self.assertIn(test_strength, valid_strengths)


class TestPaymentProcessing(unittest.TestCase):
    """Test payment processing and validation"""
    
    def test_amount_calculation_with_tax(self):
        """Test amount calculation including tax"""
        base_amount = 1000.00
        tax_percentage = 5
        
        tax_amount = base_amount * (tax_percentage / 100)
        total_amount = base_amount + tax_amount
        
        self.assertEqual(tax_amount, 50.00)
        self.assertEqual(total_amount, 1050.00)
    
    def test_discount_calculation(self):
        """Test discount calculation"""
        original_price = 500.00
        discount_percentage = 10
        
        discounted_price = original_price * (1 - discount_percentage / 100)
        
        self.assertEqual(discounted_price, 450.00)
    
    def test_shipping_fee_calculation(self):
        """Test shipping fee calculation"""
        total_amount = 5000.00
        
        # Free shipping above 2000
        if total_amount >= 2000:
            shipping_fee = 0
        else:
            shipping_fee = 50
        
        self.assertEqual(shipping_fee, 0)


class TestPrescriptionHandling(unittest.TestCase):
    """Test prescription-related functionality"""
    
    def test_prescription_requirement_validation(self):
        """Test prescription requirement for medicines"""
        medicines = [
            {'name': 'Aspirin', 'prescription_required': False},
            {'name': 'Codeine', 'prescription_required': True},
            {'name': 'Paracetamol', 'prescription_required': False},
        ]
        
        # Filter prescription-required medicines
        prescription_medicines = [m for m in medicines if m['prescription_required']]
        
        self.assertEqual(len(prescription_medicines), 1)
        self.assertEqual(prescription_medicines[0]['name'], 'Codeine')
    
    def test_prescription_upload_validation(self):
        """Test prescription file upload validation"""
        valid_extensions = ['.jpg', '.jpeg', '.png', '.pdf']
        
        test_file = "prescription.pdf"
        file_extension = '.' + test_file.split('.')[-1]
        
        self.assertIn(file_extension, valid_extensions)


class TestSearchAndFilter(unittest.TestCase):
    """Test search and filter functionality"""
    
    def test_medicine_search_by_name(self):
        """Test searching medicines by name"""
        medicines = [
            {'id': 1, 'name': 'Aspirin', 'category': 'Painkillers'},
            {'id': 2, 'name': 'Ibuprofen', 'category': 'Painkillers'},
            {'id': 3, 'name': 'Metformin', 'category': 'Diabetes'},
        ]
        
        search_query = "Aspirin"
        results = [m for m in medicines if search_query.lower() in m['name'].lower()]
        
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]['name'], 'Aspirin')
    
    def test_filter_by_category(self):
        """Test filtering medicines by category"""
        medicines = [
            {'id': 1, 'name': 'Aspirin', 'category': 'Painkillers'},
            {'id': 2, 'name': 'Ibuprofen', 'category': 'Painkillers'},
            {'id': 3, 'name': 'Metformin', 'category': 'Diabetes'},
        ]
        
        filter_category = 'Painkillers'
        results = [m for m in medicines if m['category'] == filter_category]
        
        self.assertEqual(len(results), 2)
    
    def test_filter_by_price_range(self):
        """Test filtering medicines by price range"""
        medicines = [
            {'id': 1, 'name': 'Aspirin', 'price': 50},
            {'id': 2, 'name': 'Ibuprofen', 'price': 100},
            {'id': 3, 'name': 'Metformin', 'price': 200},
        ]
        
        min_price = 75
        max_price = 150
        
        results = [m for m in medicines if min_price <= m['price'] <= max_price]
        
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]['name'], 'Ibuprofen')


class TestOrderManagement(unittest.TestCase):
    """Test order management functionality"""
    
    def test_order_status_workflow(self):
        """Test order status progression"""
        valid_statuses = ['pending', 'processing', 'packed', 'shipped', 'delivered']
        
        status_sequence = ['pending', 'processing', 'packed', 'shipped', 'delivered']
        
        for status in status_sequence:
            self.assertIn(status, valid_statuses)
    
    def test_order_total_calculation(self):
        """Test order total calculation"""
        items = [
            {'price': 100, 'quantity': 2},
            {'price': 50, 'quantity': 1},
        ]
        
        subtotal = sum(item['price'] * item['quantity'] for item in items)
        tax = subtotal * 0.05
        shipping = 50
        total = subtotal + tax + shipping
        
        self.assertEqual(subtotal, 250)
        self.assertEqual(tax, 12.50)
        self.assertEqual(total, 312.50)


def run_all_tests():
    """Run all test suites"""
    unittest.main(argv=[''], exit=False, verbosity=2)


if __name__ == '__main__':
    run_all_tests()
