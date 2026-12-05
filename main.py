import pandas
from google_play_scraper import Sort, reviews

from dark_patterns import DARK_PATTERNS


def main():
    unique_reviews = set()

    continuation_token = None

    for page in range(300):
        print(f"\r{page}", flush=True, end="")
        if continuation_token is None:
            result_page, continuation_token = reviews(
                "br.com.brainweb.ifood",
                lang="pt",
                country="br",
                sort=Sort.NEWEST,
                count=200,
            )

        else:
            result_page, continuation_token = reviews(
                "br.com.brainweb.ifood",
                lang="pt",
                country="br",
                sort=Sort.NEWEST,
                count=200,
                continuation_token=continuation_token,
            )
        for review in result_page:
            review_content = str(review.get("content"))

            if len(review_content) < 15:
                continue

            pattern_score = 0
            for pattern in DARK_PATTERNS:
                if pattern in review_content:
                    pattern_score += DARK_PATTERNS[pattern]

            reviewId = review.get("reviewId")

            unique_reviews.add((reviewId, pattern_score, review_content))

    unique_reviews = list(unique_reviews)

    unique_reviews.sort(key=lambda a: a[1], reverse=True)
    
    df = pandas.DataFrame(unique_reviews, columns=["score", "ReviewId", "content"])
    df.to_csv("reviews.csv", index=False)

    print(f"\r{len(unique_reviews)}", flush=True, end="")

if __name__ == "__main__":
    main()
