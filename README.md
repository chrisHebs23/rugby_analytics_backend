# Rugby Analytics Backend

A FastAPI backend to manage and retrieve rugby analytics data from a Supabase database.

## Setup and Installation

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd rugby-analytics-backend
   ```

2. **Create and activate a virtual environment:**
   ```bash
   # On Windows
   python -m venv venv
   venv\Scripts\activate

   # On macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Create a `.env` file:**
   Create a `.env` file in the root directory of the project and add your Supabase credentials:
   ```
   SUPABASE_URL="your-supabase-url"
   SUPABASE_PUBLISHABLE_KEY="your-supabase-key"
   ```

## Running the Application

To run the application, use the following command:
```bash
uvicorn app.main:app --reload
```
The application will be available at `http://127.0.0.1:8000`.

## API Endpoints

### Teams

* **GET `/teams/`**
  * **Description:** Retrieves a list of all teams.
  * **Response:** A JSON array of team objects.

## Database Schema

### `team` table
```sql
CREATE TABLE team (
  id uuid NOT NULL DEFAULT gen_random_uuid(),
  created_at timestamp WITH TIME ZONE NOT NULL DEFAULT now(),
  updated_at timestamp WITHOUT TIME ZONE NULL,
  name text NULL,
  country text NULL,
  emblem text NULL,
  country_colors json NULL,
  country_flag text NULL,
  CONSTRAINT team_pkey PRIMARY KEY (id)
);
```
