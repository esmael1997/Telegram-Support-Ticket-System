# Telegram Support Ticket System

A production-style backend system combining Telegram Bot + PostgreSQL + REST API for managing support tickets.

## Features

- Telegram-based ticket creation system
- PostgreSQL database storage
- Admin panel inside Telegram
- Ticket status management
- Slack/email notification integration
- REST API (FastAPI) for external access

## Architecture

- Bot Layer (Telegram UI)
- Service Layer (Business Logic)
- Data Layer (PostgreSQL)
- API Layer (FastAPI)

## Tech Stack

- Python
- python-telegram-bot
- PostgreSQL
- SQLAlchemy
- FastAPI
- Docker (optional)

## Future Improvements

- JWT Auth for API
- Web dashboard
- Redis queue for notifications