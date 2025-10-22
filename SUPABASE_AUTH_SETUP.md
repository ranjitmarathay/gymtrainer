# Supabase Authentication Setup Guide

## Step 1: Enable Email Auth in Supabase Dashboard

1. Go to your Supabase project dashboard
2. Click **Authentication** in the left sidebar
3. Click **Providers**
4. Make sure **Email** is enabled (it should be by default)
5. Optionally disable "Confirm email" for easier testing
   - Go to Authentication → Email Templates → Confirm signup
   - You can disable this during development

## Step 2: Configure Site URL (Important for redirects)

1. Go to **Authentication** → **URL Configuration**
2. Set **Site URL**: `http://localhost:5001` (or your production URL later)
3. Add **Redirect URLs**:
   - `http://localhost:5001/**`
   - `gymtrainer://` (for React Native deep linking)

## Step 3: Update RLS Policies (Already done in schema)

The SQL schema you ran already includes Row Level Security policies that:
- Users can only see their own data
- Auth is handled automatically via `auth.uid()`

## Step 4: Get Your Supabase Anon Key

You already have this in your `.env` file, but if you need it:
1. Go to **Project Settings** → **API**
2. Copy the **anon/public** key

## Authentication Flow

```
User signs up
    ↓
Supabase creates auth user
    ↓
Backend creates user profile
    ↓
User logs in
    ↓
Gets JWT token
    ↓
Token sent with all API requests
    ↓
Backend verifies token
    ↓
Access granted to user's data
```

## What We're Building

- **Backend**: FastAPI endpoints for signup/login
- **Frontend**: Login & Signup screens in React Native
- **Auth State**: Context to manage logged-in user
- **Protected Routes**: Only show main app when logged in
