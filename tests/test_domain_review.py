import unittest

from src.obelisk.domain_review import DomainReview, review_lane, review_score


class DomainReviewTests(unittest.TestCase):
    def test_review_lane(self) -> None:
        item = DomainReview(71, 22, 26, 81)
        self.assertEqual(review_score(item), 167)
        self.assertEqual(review_lane(item), "ship")


if __name__ == "__main__":
    unittest.main()
