const express = require('express');
const nodemailer = require('nodemailer');
const cors = require('cors');
require('dotenv').config();

const app = express();
const PORT = process.env.PORT || 3000;

// Middleware
app.use(cors());
app.use(express.json());

// Serve static files
app.use(express.static('./'));

// Gmail credentials (replace with your details)
const SENDER_EMAIL = 'siddharthsiddharthporwal@gmail.com'; // Your Gmail
const SENDER_PASSWORD = process.env.GMAIL_PASSWORD || 'your_app_password_here'; // Gmail App Password
const RECIPIENT_EMAIL = 'siddharthsiddharthporwal@gmail.com'; // Where to send

// Configure nodemailer transporter
const transporter = nodemailer.createTransport({
  service: 'gmail',
  auth: {
    user: SENDER_EMAIL,
    pass: SENDER_PASSWORD,
  },
});

// Email endpoint
app.post('/api/send-yes', async (req, res) => {
  try {
    // Email content
    const mailOptions = {
      from: SENDER_EMAIL,
      to: RECIPIENT_EMAIL,
      subject: '💖 She Said YES! 💖',
      html: `
        <div style="font-family: 'Playfair Display', serif; text-align: center; padding: 40px; background: linear-gradient(135deg, #1a0a14 0%, #0a0a0a 100%); color: #fff;">
          <h1 style="font-size: 48px; margin-bottom: 20px;">🥰 SHE SAID YES! 🥰</h1>
          <p style="font-size: 18px; color: #f8b4d9; margin-bottom: 30px;">
            The most beautiful moment of my life just happened!
          </p>
          <div style="background: rgba(248,180,217,0.1); border: 2px solid #e91e8c; border-radius: 16px; padding: 30px; margin: 20px 0;">
            <p style="font-size: 16px; line-height: 1.8; color: #ddd;">
              From this day forward,<br>
              I choose you — your laughter,<br>
              your silences, your storms and your sunshine.<br>
              All of you. Always.
            </p>
          </div>
          <p style="font-size: 14px; color: #888; margin-top: 30px;">
            — Siddharth 💌
          </p>
        </div>
      `,
    };

    // Send email
    await transporter.sendMail(mailOptions);
    res.json({ success: true, message: 'Email sent successfully!' });
  } catch (error) {
    console.error('Email error:', error);
    res.status(500).json({ success: false, error: error.message });
  }
});

// Health check
app.get('/api/health', (req, res) => {
  res.json({ status: 'Server is running!' });
});

app.listen(PORT, () => {
  console.log(`🎀 Proposal server running on http://localhost:${PORT}`);
  console.log(`📧 Emails will be sent to: ${RECIPIENT_EMAIL}`);
});
