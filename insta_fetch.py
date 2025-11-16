from instaloader import Instaloader, Post
import re

# Initialize Instaloader instance
loader = Instaloader()

# Replace with your Instagram credentials
USERNAME = "safire042025"
PASSWORD = "safire123"

try:
    # Login to Instagram
    loader.login(USERNAME, PASSWORD)
    print("Successfully logged in!")
except Exception as e:
    print(f"Failed to login: {str(e)}")

def get_shortcode(url: str):
    """Extract Instagram shortcode from post URL"""
    m = re.search(r"instagram\.com/p/([^/?#&]+)", url)
    return m.group(1) if m else None

def fetch_post_data(url: str):
    shortcode = get_shortcode(url)
    if not shortcode:
        print("Invalid Instagram post URL.")
        return

    try:
        post = Post.from_shortcode(loader.context, shortcode)
        
        # Caption
        print("\n📸 Caption:")
        print(post.caption or "[No caption]")
        
        # Fetch top 10 comments
        print("\n💭 Top 10 Comments:")
        comment_count = 0
        for comment in post.get_comments():
            print(f"\n👤 {comment.owner.username}:")
            print(comment.text)
            comment_count += 1
            if comment_count >= 10:
                break
                
        if comment_count == 0:
            print("No comments found on this post.")
            
    except Exception as e:
        print(f"Error fetching post data: {str(e)}")

    # Top 10 comments
    print("\n💬 Top 10 Comments:")
    comments = post.get_comments()
    for i, comment in enumerate(comments):
        if i >= 10:
            break
        print(f"{i+1}. {comment.owner.username}: {comment.text}")

# Example usage
if __name__ == "__main__":
    link = input("Enter Instagram post URL: ")
    fetch_post_data(link)
