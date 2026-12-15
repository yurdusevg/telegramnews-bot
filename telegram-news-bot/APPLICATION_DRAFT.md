# NotifyX — Open-Source Application Draft

This draft is based only on functionality present in the repository. Features not yet implemented are labeled as planned or under development.

## Project Name

NotifyX Telegram News Bot

## One-Line Summary

NotifyX is an open-source Telegram bot that delivers RSS news by category and supports persistent, scheduled news alerts.

## Short Description

NotifyX enables Telegram users to request news from seven categories and create recurring alerts for selected topics. The current implementation uses RSS feeds, SQLite for alarm persistence, and Docker or Python deployment. The project is designed to be simple to install, inspect, and extend.

## Detailed Description

NotifyX is a practical, lightweight news delivery tool for Telegram. Users can list available categories, request recent headlines, configure recurring category alerts, review active alarms, and cancel subscriptions.

The repository currently implements:

- Seven configurable news categories
- RSS feed retrieval
- Telegram commands for categories and news
- Per-chat, per-category scheduled alerts
- SQLite persistence for alarm settings
- Automatic restoration of saved alarms after restart
- Python and Docker deployment paths
- GitHub Actions syntax and test validation

AI capabilities are not complete. Potential future work includes topic classification, summarization, personalization, and duplicate detection. These features should be submitted and promoted only after implementation and testing. No AI-powered result should currently be presented as a completed feature.

## Problem

Users who follow several sources or topics need a simple way to receive organized headlines without repeatedly checking different websites. A configurable Telegram interface can reduce friction, while category-based recurring alerts support lightweight, opt-in delivery.

## Solution

NotifyX separates feed configuration, Telegram command handling, scheduling, and alarm persistence into small Python modules. It provides an accessible interface for users and a modular codebase for contributors to add providers or features.

## Why Open Source?

Making NotifyX open source allows developers and users to inspect feed behavior, verify credential handling, contribute integrations, and adapt the bot for communities or news sources. Open development also provides transparency around the project's current scope and its future AI roadmap.

## Target Users

- Telegram community members
- Community and channel administrators
- Developers building category-based news tools
- Organizations that need a configurable RSS alert prototype
- Open-source contributors interested in Python, Telegram bots, RSS, scheduling, and future AI-assisted news features

## Technology Stack

- Python
- python-telegram-bot
- feedparser
- SQLite
- Docker and Docker Compose
- GitHub Actions
- pytest

## Current Development Status

### Completed

- RSS-based category retrieval
- Seven category definitions
- Telegram command handlers
- Scheduled recurring alarms
- SQLite alarm storage
- Alarm listing and cancellation
- Alarm restoration after restart
- Windows setup automation
- Docker deployment
- MIT license
- Contributor and security documentation
- Automated CI test and compilation checks

### In Development / Planned

- AI-assisted topic classification
- AI-assisted summarization
- Personalized feed ranking
- Duplicate detection
- Expanded RSS provider configuration
- More comprehensive integration tests
- Feed reliability and error monitoring

## Open-Source Impact Statement

NotifyX can serve as a transparent reference implementation for Telegram bots that combine RSS aggregation, scheduling, and local persistence. It lowers the barrier for contributors and organizations to build useful news delivery tools without a proprietary backend. The project will only describe AI integrations as implemented after they are operational, tested, and documented.

## Contribution Areas

- RSS source adapters
- Feed error handling and validation
- Unit and integration testing
- Docker and hosting documentation
- Internationalization
- User preference management
- Responsible AI-assisted summarization and classification

## Public Repository Claims Checklist

- Do not claim that NotifyX has a hosted production service unless one is publicly available.
- Do not claim that AI features are implemented unless code and tests exist.
- Do not claim commercial adoption or user metrics unless verified.
- Do not publish bot tokens or personal Telegram data.
- Cite external feed sources accurately and comply with their terms.
