import unittest
from scripts.check_ko_editorial import check


def review(title="메모리가 얼마나 필요할까", lead="서버 두 대에서 메모리 사용량을 비교했습니다.", body="본문", extra=""):
    return check(f"---\ntitle: '{title}'\nexcerpt: '{lead}'\n{extra}\n---\n\n{body}")


class EditorialTest(unittest.TestCase):
    def test_limits(self):
        self.assertFalse(review("가"*55, "나"*140)[0])
        self.assertTrue(review("가"*56)[0])
        self.assertTrue(review(lead="나"*141)[0])
        self.assertTrue(review(extra="seo_title: " + "가"*76)[0])

    def test_repeated(self):
        self.assertTrue(review("같은 말", "같은 말")[0])
        self.assertTrue(review(body=("중복"*40+"\n\n")*2)[0])

    def test_exclusions(self):
        self.assertFalse(review("가"*100, extra="published: false")[0])
        self.assertEqual(review(body="```python\n리이트카드\n```"), ([], []))
        self.assertFalse(review(body="## 참고 자료\n\n리이트카드")[1])

    def test_evidence(self):
        self.assertTrue(review(body="새 실측이 없습니다.")[0])
        self.assertFalse(review(lead="가정에 따라 계산했습니다.", body="새 실측이 없습니다.")[0])

    def test_review(self):
        self.assertTrue(review(body="닫힘 형태")[1])
        self.assertTrue(review("1% 2% 3%")[0])
        self.assertTrue(check("본문")[0])
