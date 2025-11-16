from instaloader import Instaloader, Post
import re, time

USERNAME = "safire042025"

loader = Instaloader()

try:
    loader.load_session_from_file(USERNAME)
    print(f"✅ Loaded saved session for {USERNAME}")
except Exception as e:
    print(f"⚠️ Could not load session: {e}")
    print("Run 'instaloader -l your_username' once in terminal to create a session.")
    exit()https://www.instagram.com/p/DQYtezqjPhA/

def get_shortcode(url: str):
    m = re.search(r"instagram\.com/p/([^/?#&]+)", url)
    return m.group(1) if m else None

def fetch_post_data(url: str):
    shortcode = get_shortcode(url)
    if not shortcode:
        print("❌ Invalid Instagram post URL.")
        return None

    try:
        post = Post.from_shortcode(loader.context, shortcode)
        print("✅ Post loaded successfully")
    except Exception as e:
        print(f"❌ Could not load post: {e}")
        return None

    caption = post.caption or "[No caption]"
    print("\n📸 Caption:\n", caption)

    comments_list = []
    print("\n💬 Fetching up to 10 comments...")

    try:
        for i, comment in enumerate(post.get_comments()):
            if i >= 10:
                break
            comments_list.append({
                "username": comment.owner.username,
                "text": comment.text
            })
            print(f"{i+1}. @{comment.owner.username}: {comment.text}")
            time.sleep(1.5)   # polite delay
    except Exception as e:
        print(f"⚠️ Could not fetch comments: {e}")

    if not comments_list:
        print("No comments found or comments restricted.")

    return {"caption": caption, "comments": comments_list}

if __name__ == "__main__":
    link = input("Enter Instagram post URL: ")
    data = fetch_post_data(link)
    if data:
        print("\n✅ Data ready for Sentiment Analysis Stage!")
