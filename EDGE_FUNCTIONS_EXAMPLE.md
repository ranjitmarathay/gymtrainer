# Supabase Edge Functions Example

If you want to use Supabase Edge Functions instead of Railway, you'd need to rewrite your Python code in TypeScript/Deno.

## Example: Workout Recommendation Function

This is what your FastAPI Python endpoint would look like as a Supabase Edge Function:

```typescript
// supabase/functions/workout-recommendation/index.ts
import { serve } from "https://deno.land/std@0.168.0/http/server.ts"
import { createClient } from 'https://esm.sh/@supabase/supabase-js@2'

const openai_key = Deno.env.get('OPENAI_API_KEY')!

serve(async (req) => {
  try {
    const { history, user_id } = await req.json()

    // Call OpenAI
    const response = await fetch('https://api.openai.com/v1/chat/completions', {
      method: 'POST',
      headers: {
        'Authorization': `Bearer ${openai_key}`,
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        model: 'gpt-4o-mini',
        messages: [
          {
            role: 'system',
            content: 'You are a professional personal trainer...'
          },
          {
            role: 'user',
            content: buildPrompt(history)
          }
        ],
        temperature: 0.7,
        max_tokens: 500
      })
    })

    const data = await response.json()
    const recommendation = data.choices[0].message.content

    // Save to Supabase if user_id provided
    if (user_id) {
      const supabase = createClient(
        Deno.env.get('SUPABASE_URL')!,
        Deno.env.get('SUPABASE_SERVICE_ROLE_KEY')!
      )

      await supabase.from('recommendations').insert({
        user_id,
        recommendation_type: 'workout',
        recommendation,
        history_snapshot: history
      })
    }

    return new Response(
      JSON.stringify({ recommendation, status: 'success' }),
      { headers: { 'Content-Type': 'application/json' } }
    )
  } catch (error) {
    return new Response(
      JSON.stringify({ error: error.message, status: 'error' }),
      { status: 500, headers: { 'Content-Type': 'application/json' } }
    )
  }
})

function buildPrompt(history: any[]) {
  let prompt = "Based on my recent activity:\n\n"
  history.forEach((day, i) => {
    const daysAgo = history.length - i - 1
    const label = daysAgo === 0 ? "Today" : daysAgo === 1 ? "Yesterday" : `${daysAgo} days ago`
    prompt += `${label}:\n`
    prompt += `  - Workout: ${day.workout}\n`
    prompt += `  - Nutrition: ${day.nutrition}\n`
    prompt += `  - Sleep: ${day.sleep}\n\n`
  })
  prompt += "What should I work out today? Please provide specific exercises and reasoning."
  return prompt
}
```

## Deploy Edge Functions

```bash
# Install Supabase CLI
brew install supabase/tap/supabase

# Login
supabase login

# Link to your project
supabase link --project-ref mwdpgiwteyidmgxnwtqk

# Create function
supabase functions new workout-recommendation

# Deploy
supabase functions deploy workout-recommendation --no-verify-jwt
```

## Pros of Edge Functions
- ✅ Everything in Supabase (no separate hosting)
- ✅ Global edge network (low latency)
- ✅ Auto-scales
- ✅ Free tier included

## Cons for Your Project
- ❌ Need to rewrite all Python code to TypeScript
- ❌ OpenAI library not as mature in Deno
- ❌ More work upfront
- ❌ Different debugging/development experience

## Recommendation

**Stick with Railway + Python/FastAPI:**
- Your code is already written
- Python OpenAI SDK is excellent
- FastAPI gives you auto-docs at /docs
- Railway deployment is just as easy
- Can always migrate to Edge Functions later if needed

## When to Use Edge Functions

Good for:
- New projects starting from scratch
- Simple serverless functions
- Need global edge deployment
- TypeScript/Deno preference
- Want everything in Supabase dashboard

Not ideal for:
- Complex Python applications (like yours)
- Heavy dependencies
- Long-running processes
- Existing Python codebases
