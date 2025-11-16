import instaloader
from itertools import islice

# Create Instaloader instance
L = instaloader.Instaloader()

# OPTIONAL: login if you need access to private posts or your own account
# L.login("your_username", "your_password")

# The post URL
POST_URL = "https://www.instagram.com/p/DPOq09TjEsY/"  # <-- replace with real post URL

# Extract shortcode from URL
shortcode = POST_URL.strip("/").split("/")[-1]

# Load the post
try:
    post = instaloader.Post.from_shortcode(L.context, shortcode)
except Exception as e:
    print(f"Error loading post: {e}")
    raise SystemExit

# Get all comments
try:
    comments = list(post.get_comments())
except Exception as e:
    print(f"Error fetching comments: {e}")
    raise SystemExit

# Take the first 10 (oldest) comments
top_10 = list(islice(comments, 10))

# Print comments
if not top_10:
    print("No comments found or comments are restricted.")
else:
    for i, c in enumerate(top_10, start=1):
        print(f"{i}. {c.owner.username}: {c.text}")
