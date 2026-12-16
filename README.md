# Food Ordering App

A small Django web application that shows a restaurant menu grouped by category. Menu items are created and managed through the Django admin site, and visitors can browse the menu and open a detail page for each dish.

## Features

- **Menu page** (`/`): lists all menu items grouped by category (Starters, Salads, Main Dishes, Desserts), newest first. Each entry shows the dish name, its ingredients and its price.
- **Item details page** (`/item/<id>`): shows the details of a single menu item.
- **Admin site** (`/admin/`): add, edit, search and filter menu items, with an availability status (Available / Unavailable) for each item.
- **QR code helper** (`src/main.py`): generates a QR code image that points to the local menu URL.

## Tech stack

- Python 3.15 (see `.python-version` and `pyproject.toml`)
- Django 6.1 with the built-in SQLite database
- Bootstrap 6 (loaded from a CDN) for styling
- `pillow` and `qrcode` for the QR code helper
- [uv](https://docs.astral.sh/uv/) for dependency management

## Project structure

```
Food_Ordering_App/
├── manage.py                  # Django command-line entry point
├── pyproject.toml             # Project metadata and dependencies
├── uv.lock                    # Locked dependency versions
├── mysite/                    # Django project configuration
│   ├── settings.py            # Settings (database, apps, templates, ...)
│   ├── urls.py                # Root URL configuration (admin + food_ordering)
│   ├── asgi.py / wsgi.py      # Deployment entry points
├── food_ordering/             # Main Django app
│   ├── models.py              # FoodItem model
│   ├── views.py               # MenuList and ItemDetails views
│   ├── urls.py                # App URLs ('' and 'item/<pk>')
│   ├── admin.py               # Admin configuration for FoodItem
│   ├── migrations/            # Database migrations
│   └── templates/             # base.html, index.html, menu_item_details.html
└── src/                       # Standalone helper scripts
    ├── main.py                # Generates images/food_ordering.png (QR code)
    ├── images/                # Generated images
    └── food_ordering_app/     # Placeholder package (not used by the web app)
```

## Data model

Each menu item is a `FoodItem` with:

| Field         | Description                                                        |
|---------------|--------------------------------------------------------------------|
| `meal`        | Name of the dish (unique)                                          |
| `ingredients` | Free-text list of ingredients                                      |
| `price`       | Decimal price (up to 10 digits, 2 decimal places)                  |
| `category`    | One of `starters`, `salads`, `main_dishes`, `desserts`             |
| `author`      | The user who created the item (required; a user cannot be deleted while they have items) |
| `status`      | `1` = Available (default), `0` = Unavailable                       |
| `created_at`  | Set automatically when the item is created                         |
| `updated_at`  | Updated automatically on every save                                |
