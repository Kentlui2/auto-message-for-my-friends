import os, ssl, smtplib, logging, schedule, time, random
from email.message import EmailMessage

# Logging setup
logging.basicConfig(
    filename="email_log.txt",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Fixed for Replit - use Secrets tab
EMAIL_USER = os.getenv("EMAIL_USER")
EMAIL_PASS = os.getenv("EMAIL_PASS")

# RANDOM CONTENT COLLECTIONS
motivational_quotes = [
    "The only way to do great work is to love what you do. - Steve Jobs",
    "Innovation distinguishes between a leader and a follower. - Steve Jobs",
    "Your limitation—it's only your imagination.",
    "Push yourself, because no one else is going to do it for you.",
    "Great things never come from comfort zones.",
    "Dream it. Wish it. Do it.",
    "Success doesn't just find you. You have to go out and get it.",
    "The harder you work for something, the greater you'll feel when you achieve it.",
    "Dream bigger. Do bigger.",
    "Don't stop when you're tired. Stop when you're done.",
    "Wake up with determination. Go to bed with satisfaction.",
    "Do something today that your future self will thank you for.",
    "Little things make big days.",
    "It's going to be hard, but hard does not mean impossible.",
    "Don't wait for opportunity. Create it."
]

bible_verses = [
    "For I know the plans I have for you, declares the Lord, plans to prosper you and not to harm you, to give you hope and a future. - Jeremiah 29:11",
    "I can do all things through Christ who strengthens me. - Philippians 4:13",
    "Trust in the Lord with all your heart and lean not on your own understanding. - Proverbs 3:5",
    "Be strong and courageous. Do not be afraid; do not be discouraged, for the Lord your God will be with you wherever you go. - Joshua 1:9",
    "Cast all your anxiety on him because he cares for you. - 1 Peter 5:7",
    "The Lord your God is with you, the Mighty Warrior who saves. He will take great delight in you; in his love he will no longer rebuke you, but will rejoice over you with singing. - Zephaniah 3:17",
    "And we know that in all things God works for the good of those who love him, who have been called according to his purpose. - Romans 8:28",
    "Have I not commanded you? Be strong and courageous. Do not be afraid; do not be discouraged, for the Lord your God will be with you wherever you go. - Joshua 1:9",
    "But those who hope in the Lord will renew their strength. They will soar on wings like eagles; they will run and not grow weary, they will walk and not be faint. - Isaiah 40:31",
    "The Lord is my shepherd, I lack nothing. - Psalm 23:1",
    "This is the day the Lord has made; let us rejoice and be glad in it. - Psalm 118:24",
    "Peace I leave with you; my peace I give you. I do not give to you as the world gives. Do not let your hearts be troubled and do not be afraid. - John 14:27"
]

quran_verses = [
    "And whoever relies upon Allah - then He is sufficient for him. Indeed, Allah will accomplish His purpose. - Quran 65:3",
    "And it is He who created the heavens and earth in truth. And the day He says, 'Be,' and it is, His word is the truth. - Quran 6:73",
    "And Allah would not punish them while they seek forgiveness. - Quran 8:33",
    "So remember Me; I will remember you. And be grateful to Me and do not deny Me. - Quran 2:152",
    "And whoever fears Allah - He will make for him a way out. And will provide for him from where he does not expect. - Quran 65:2-3",
    "But perhaps you hate a thing and it is good for you; and perhaps you love a thing and it is bad for you. And Allah knows, while you know not. - Quran 2:216",
    "And give good tidings to the patient, Who, when disaster strikes them, say, 'Indeed we belong to Allah, and indeed to Him we will return.' - Quran 2:155-156",
    "And Allah is the best of planners. - Quran 8:30",
    "So be patient. Indeed, the promise of Allah is truth. - Quran 30:60",
    "And whoever does righteous deeds, whether male or female, while being a believer - those will enter Paradise and will not be wronged, [even as much as] the speck on a date seed. - Quran 4:124",
    "And it is Allah who sends down rain from heaven, and We produce thereby the vegetation of vegetation of every kind. - Quran 6:99",
    "And whatever you have of favor - it is from Allah. - Quran 16:53"
]

random_messages = [
    "Hope you're having an amazing day! Remember to smile! 😊",
    "Just wanted to remind you that you're awesome!",
    "Take a deep breath and remember how far you've come!",
    "You've got this! Whatever challenge you're facing today, you can handle it!",
    "Remember to drink water and be kind to yourself today!",
    "You make the world a better place just by being in it!",
    "Today is full of possibilities. Go make something great happen!",
    "You're stronger than you think and more loved than you know!",
    "Don't forget to celebrate the small wins today!",
    "You're doing better than you think you are. Keep going!",
    "The world needs your unique gifts. Share them boldly!",
    "Remember: progress, not perfection!",
    "You have the power to make today amazing!",
    "Believe in yourself as much as I believe in you!",
    "You're not just surviving, you're thriving!"
]

def send_email(subject, recipients, body_text=None, body_html=None):
    try:
        msg = EmailMessage()
        msg["Subject"] = subject
        msg["From"] = EMAIL_USER
        msg["To"] = ", ".join(recipients)

        # Plain text + HTML
        if body_html:
            msg.set_content(body_text or "This email has HTML content.")
            msg.add_alternative(body_html, subtype="html")
        else:
            msg.set_content(body_text or "Hello from Python!")

        # Send
        context = ssl.create_default_context()
        with smtplib.SMTP("smtp.gmail.com", 587) as smtp:
            smtp.starttls(context=context)
            smtp.login(EMAIL_USER, EMAIL_PASS)
            smtp.send_message(msg)

        logging.info(f"✅ Email sent to {recipients}")
        print(f"✅ Email sent to {recipients}")

    except Exception as e:
        logging.error(f"❌ Error sending email: {e}")
        print(f"❌ Error: {e}")

def get_random_message():
    """Get a random message from all categories"""
    message_type = random.choice(['motivational', 'bible', 'quran', 'random'])
    
    if message_type == 'motivational':
        content = random.choice(motivational_quotes)
        category = "💪 Daily Motivation"
    elif message_type == 'bible':
        content = random.choice(bible_verses)
        category = "🙏 Daily Bible Verse"
    elif message_type == 'quran':
        content = random.choice(quran_verses)
        category = "📖 Daily Quran Verse"
    else:
        content = random.choice(random_messages)
        category = "😊 Daily Reminder"
    
    return content, category

def create_html_message(content, category):
    """Create a nice HTML email template"""
    html = f"""
    <html>
      <body style="font-family: Arial, sans-serif; max-width: 600px; margin: 0 auto; padding: 20px;">
        <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 20px; border-radius: 10px; text-align: center; margin-bottom: 20px;">
          <h2 style="margin: 0; font-size: 24px;">{category}</h2>
        </div>
        
        <div style="background-color: #f8f9fa; padding: 20px; border-radius: 10px; border-left: 4px solid #667eea;">
          <p style="font-size: 18px; line-height: 1.6; margin: 0; font-style: italic;">
            "{content}"
          </p>
        </div>
        
        <div style="text-align: center; margin-top: 20px; color: #666;">
          <p>Sent with ❤️ from your automated friend</p>
          <p style="font-size: 12px;">Have a wonderful day!</p>
        </div>
      </body>
    </html>
    """
    return html

def daily_message_job():
    """Send a random daily message to multiple friends"""
    # FIXED: Added missing commas and removed empty email
    recipients = [
        "J.m.mschoolmail@gmail.com",        
        "johnlenreyasombrado@gmail.com",
        "simbajontonirose@gmail.com",
        "raicaindanan@gmail.com",
        "jharmaidaa@gmail.com",
        "fernandomaraguinot@gmail.com"
        # Add more friends here...
    ]
    
    # Get random content
    content, category = get_random_message()
    
    # Create both text and HTML versions
    plain_text = f"{category}\n\n{content}\n\nHave a wonderful day!\nSent with love ❤️"
    html_content = create_html_message(content, category)
    
    # Send the SAME message to ALL friends
    send_email(
        subject=f"{category} - {time.strftime('%B %d, %Y')}",
        recipients=recipients,  # Sends to everyone at once
        body_text=plain_text,
        body_html=html_content
    )

# SCHEDULE THE DAILY MESSAGE
# Change the time to whenever you want to send (24-hour format)
schedule.every().day.at("06:30").do(daily_message_job)  # Sends at 6:30 AM

# FOR TESTING - Send one message right now (uncomment to test)
# daily_message_job()

print("🌟 Daily message sender is running!")
print("📅 Will send a random message every day at 6:30 AM")
print("⏰ Current time:", time.strftime('%Y-%m-%d %H:%M:%S'))
print("🛑 Press CTRL+C to stop")

try:
    while True:
        schedule.run_pending()
        time.sleep(60)  # Check every minute
except KeyboardInterrupt:
    print("\n🛑 Daily message sender stopped.")
    logging.info("Daily message sender stopped by user")