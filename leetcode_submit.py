import argparse
import logging
from file1 import submit_file_to_leetcode, get_question_id_from_slug

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("-l", "--log-level", dest="log_level", default="INFO")
    parser.add_argument("-o", "--output-path", dest="output_path", default="verify_result.json")
    parser.add_argument("-u", "--url", dest="url", required=True, help="LeetCode problem URL")
    parser.add_argument("-t", "--csrf-token", dest="csrf_token", required=True)
    parser.add_argument("-c", "--cookies", dest="cookies", required=True)
    parser.add_argument("-i", "--input-path", dest="input_path", required=True, help="Path to solution .py file")
    args = parser.parse_args()

    logging.basicConfig(level=args.log_level)

    print(f"Fetching question_id for {args.url}...")
    question_id = get_question_id_from_slug(args.url)
    print(f"✅ Question ID: {question_id}")

    # Submit file
    result = submit_file_to_leetcode(args.input_path, args.url, cookies=args.cookies, csrf_token=args.csrf_token)
    if result:
        print(f"✅ Submission finished with status: {result.get('status_msg')}")
    else:
        print("❌ Submission failed.")
