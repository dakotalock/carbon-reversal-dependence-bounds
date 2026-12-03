from fractions import Fraction as F
from random import Random
from unittest import TestCase, main
from bounds import bounds, independent, upper, witness


class Tests(TestCase):
    def test_decision(self):
        p=(F(".02"),F(".04"),F(".08"),F(".12"))
        self.assertEqual(bounds(p,2),(0,F(".13")))
        self.assertEqual(independent(p,2),F(".02095104"))
        self.assertEqual(upper(p,3),F(".06"))
        self.assertEqual(upper(p,4),F(".02"))

    def test_minimum_two_can_be_positive(self):
        self.assertEqual(bounds([".9",".9"],2),(F(".8"),F(".9")))

    def test_zero_one(self):
        self.assertEqual(bounds([1,1,0],2),(1,1))
        self.assertEqual(bounds([1,0,0],2),(0,0))
        self.assertEqual(witness([1],1),{(1,):F(1)})

    def test_invalid(self):
        for args in [([],1),([0],0),([1],2),([2],1)]:
            with self.assertRaises(ValueError):
                bounds(*args)

    def test_500_exact_certificates(self):
        rng=Random(81)
        for _ in range(500):
            n=rng.randint(1,14)
            p=tuple(F(rng.randrange(21),20) for __ in range(n))
            k=rng.randint(1,n)
            lo,hi=bounds(p,k)
            self.assertLessEqual(lo,independent(p,k))
            self.assertLessEqual(independent(p,k),hi)
            for label,expected in [("lower",lo),("upper",hi)]:
                w=witness(p,k,label)
                self.assertEqual(sum(w.values()),1)
                self.assertTrue(all(x>0 for x in w.values()))
                self.assertLessEqual(len(w),2*(n+1))
                self.assertTrue(all(set(r)<={0,1} for r in w))
                self.assertEqual(tuple(sum(v*r[i] for r,v in w.items()) for i in range(n)),p)
                self.assertEqual(sum(v for r,v in w.items() if sum(r)>=k),expected)


if __name__=="__main__":
    main()
