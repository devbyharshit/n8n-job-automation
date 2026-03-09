#!/bin/bash

# ============================================
# Secure Credential Generator for n8n Setup
# ============================================
# This script generates cryptographically secure credentials
# for your .env file
#
# Usage: bash GENERATE_CREDENTIALS.sh
# ============================================

echo "🔐 Generating Secure Credentials for n8n Setup"
echo "============================================"
echo ""

echo "📋 Copy these values to your .env file:"
echo ""

echo "# PostgreSQL Password (32 characters, base64)"
echo -n "POSTGRES_PASSWORD="
openssl rand -base64 32 | tr -d '\n'
echo ""
echo ""

echo "# n8n Encryption Key (64 characters, hex)"
echo -n "N8N_ENCRYPTION_KEY="
openssl rand -hex 32 | tr -d '\n'
echo ""
echo ""

echo "============================================"
echo "⚠️  IMPORTANT SECURITY NOTES:"
echo "============================================"
echo "1. Copy these credentials to your .env file immediately"
echo "2. NEVER commit .env to version control"
echo "3. Store production credentials in a password manager"
echo "4. Rotate credentials every 90 days"
echo "5. These credentials are displayed only once - save them now!"
echo ""
echo "✅ After updating .env, verify it's ignored:"
echo "   git check-ignore .env"
echo ""
echo "✅ Then start your services:"
echo "   docker-compose down -v"
echo "   docker-compose up -d"
echo ""
