# Kathakadambari Posts (GitHub → WordPress Auto-Sync)

Content repository for **https://kathakadambari.in** powered by the **Kathakadambari GitHub Auto-Publisher** WordPress plugin.

Every new post lives inside `posts/<slug>/` with:
- `post.json` (title, slug, status, excerpt, categories, tags, thumbnail)
- `content.html` (ready WordPress HTML body)
- `thumbnail.png` (1280×720 featured image)

Registered in `posts/manifest.json` — the WordPress plugin checks automatically every 15 minutes (or on 1-click **Sync & Publish Now**).
