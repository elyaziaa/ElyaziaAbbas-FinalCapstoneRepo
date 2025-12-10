import requests
import sys

def get_question_id(title_slug: str):
    url = "https://leetcode.com/graphql"
    query = """
    query getQuestionId($titleSlug: String!) {
      question(titleSlug: $titleSlug) {
        questionId
        title
        difficulty
      }
    }
    """
    variables = {"titleSlug": title_slug}
    res = requests.post(url, json={"query": query, "variables": variables})
    res.raise_for_status()
    data = res.json()
    return data["data"]["question"]

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python get_question_id.py <problem-slug>")
   
        sys.exit(1)

    slug = sys.argv[1].strip().rstrip("/")
    if slug.startswith("https://leetcode.com/problems/"):
        # Extract only the slug from full URL
        slug = slug.split("problems/")[1].split("/")[0]

    q = get_question_id(slug)
    print(f"✅ Title: {q['title']}")
    print(f"🆔 Question ID: {q['questionId']}")
    print(f"⚡ Difficulty: {q['difficulty']}")
