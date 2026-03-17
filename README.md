# Shri Gaurdas Ji Maharaj - Official Website

The official digital presence of Shri Gaurdas Ji Maharaj, providing teachings, spiritual guidance, event information, and resources for devotees worldwide.

## Features

- **Home** - Guruji introduction, featured messages, upcoming events, live satsang
- **About Guruji** - Biography and philosophy
- **Teachings** - Categorized kathas and video teachings (YouTube integration)
- **Satsang & Events** - Event listings, live stream, Ekadashi events, registration
- **Bhajan** - Categorized bhakti songs with lyrics, audio, and video
- **Ashram & Mission** - Guru Parampara, ashram history
- **Gallery** - Photos and videos with category filtering
- **Temples** - Vrindavan temples and devotional places with history
- **Blog & Articles** - Spiritual articles and teachings
- **Donate** - Secure donation with multiple causes
- **Meditation Guides** - Guided meditation practices
- **Books & Publications** - Published works by Guruji
- **Contact** - Contact form, location, booking information

## Tech Stack

- **Backend**: Django 4.2
- **Database**: MongoDB (via Djongo)
- **Frontend**: Tailwind CSS (CDN) + Custom CSS
- **Fonts**: Poppins, Playfair Display (Google Fonts)

## Prerequisites

- Python 3.10+
- MongoDB 6.0+ (running locally or remote)
- pip (Python package manager)

## Setup Instructions

### 1. Clone the Repository

```bash
git clone <repository-url>
cd shri-gaurdas-ji-maharaj
```

### 2. Create Virtual Environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure MongoDB

Make sure MongoDB is running locally on the default port (27017). The database name is `shri_gaurdas_ji_maharaj`.

To install MongoDB:
- **Windows**: Download from https://www.mongodb.com/try/download/community
- **macOS**: `brew install mongodb-community`
- **Linux**: Follow https://www.mongodb.com/docs/manual/installation/

### 5. Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create Superuser

```bash
python manage.py createsuperuser
```

### 7. Run Development Server

```bash
python manage.py runserver
```

Visit http://localhost:8000 for the website and http://localhost:8000/admin for the admin panel.

## Admin Panel

The admin panel allows you to:
- Manage site settings (logo, hero image, contact info, social links)
- Add/remove events and manage registrations
- Upload teachings and categorize them
- Manage bhajans with lyrics and audio
- Add blog posts and articles
- Configure donation causes
- Upload gallery photos and videos
- Manage temple information
- Add meditation guides and books

## Project Structure

```
shri-gaurdas-ji-maharaj/
├── config/              # Django project settings
├── apps/
│   ├── core/            # Home, About, Contact, Search
│   ├── teachings/       # Teachings & Kathas
│   ├── events/          # Satsang & Events
│   ├── bhajan/          # Bhakti Bhajans
│   ├── ashram/          # Ashram & Guru Parampara
│   ├── gallery/         # Photo & Video Gallery
│   ├── temples/         # Temples of Vrindavan
│   ├── blog/            # Blog & Articles
│   ├── donate/          # Donations
│   ├── meditation/      # Meditation Guides
│   └── books/           # Books & Publications
├── templates/           # HTML templates
├── static/              # CSS, JS, Images
├── media/               # User uploads
├── manage.py
└── requirements.txt
```

## Design

- **Theme**: Calm and spiritual
- **Colors**: Saffron, Gold, White, Cream
- **Typography**: Poppins (body), Playfair Display (headings)
- **Layout**: Mobile-responsive, minimalist

## License

All rights reserved. This website is the property of Shri Gaurdas Ji Maharaj Ashram.

---

*Jai Shri Radhe* 🙏
