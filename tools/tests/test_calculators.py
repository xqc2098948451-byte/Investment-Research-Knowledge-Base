import unittest
import math
from tools.calculators import *

class CalculatorTests(unittest.TestCase):
    def test_population_document_regression(self):
        self.assertEqual(round(100*population_share(14.0489,9.538,-.0339,.06,10),1),73.9)
        self.assertEqual(round(100*population_share(14.0489,9.538,-.0339,0,25),1),72.2)
        self.assertEqual(round(100*population_share(14.0489,14.0489*.32,-.0339,.04,25),1),41.6)
    def test_bond_document_regression(self):
        for y,p in [(0.01,125.81),(.02,100),(.03,80.40),(.04,65.42),(.06,44.94),(.08,32.45)]:
            self.assertAlmostEqual(bond_metrics(100,.02,30,y)["price"],p,places=2)
        self.assertAlmostEqual(bond_hpr(100,.04,30,.04,.03),.2318845459,places=9)
        self.assertAlmostEqual(bond_hpr(100,.04,10,.04,.05),-.0310782168,places=9)
    def test_yield_round_trip(self):
        for y in [-.01,0,.035,.15]:
            self.assertAlmostEqual(bond_yield(100,.03,10,bond_metrics(100,.03,10,y,2)["price"],2),y,places=10)
    def test_duration_and_convexity(self):
        m=bond_metrics(100,.04,10,.04,2)
        self.assertAlmostEqual(m["price"],100)
        self.assertLess(m["modified_duration"],10)
        e=.00001
        plus=bond_metrics(100,.04,10,.04+e,2)["price"]
        minus=bond_metrics(100,.04,10,.04-e,2)["price"]
        self.assertAlmostEqual(-(plus-minus)/(2*e*m["price"]),m["modified_duration"],places=6)
        self.assertAlmostEqual((plus+minus-2*m["price"])/(e**2*m["price"]),m["convexity"],places=3)
    def test_reverse_dcf_document(self):
        r=reverse_dcf(699.21,.12,.03,4,terminal_margin=.15)
        self.assertEqual(round(r["terminal_year_fcff"],1),96.1)
        self.assertEqual(round(r["terminal_year_revenue"]),641)
    def test_funding(self):
        for f,want in [(1,17.50),(.8,-4.448),(.5,-37.37)]:
            r=funding_gap(0,205*.3,109.74,44,new_funding=109.74*f)
            self.assertAlmostEqual(r["ending_cash_before_new_actions"],want)
            self.assertAlmostEqual(r["gap"],max(0,-want))
        with self.assertRaises(ValueError):
            funding_gap(10,20,15,5,interest_already_deducted=True)
    def test_positions(self):
        self.assertEqual(position_size(100,100,90,lot_size=2)["units"],10)
        r=position_risk([[100,2],[80,3]],70,cost=1)
        self.assertEqual(r["average_entry"],88)
        self.assertEqual(r["scenario_loss"],91)
        self.assertEqual(position_risk([[100,1]],120,side="short")["scenario_loss"],20)
    def test_portfolio(self):
        r=portfolio_periods([.5,.5],[[.2,-.1],[-.1,.2]])
        self.assertAlmostEqual(r["total_return"],.1025)
        self.assertAlmostEqual(max_drawdown([100,120,90,110]),-.25)
        self.assertEqual(rebalance([60,40],[.5,.5]),[-10,10])
        self.assertAlmostEqual(trade_expectancy([2,-1,-1])["mean"],0)
    def test_real_and_debt(self):
        self.assertAlmostEqual(real_return(.05,.04),1.05/1.04-1)
        self.assertAlmostEqual(debt_ratio_next(1,.03,.05,.01),1.03/1.05-.01)
    def test_margin_scenario(self):
        r=linear_margin_scenario([[100,2],[80,3]],70,100,.05,cost=1)
        self.assertAlmostEqual(r["equity"],9)
        self.assertAlmostEqual(r["maintenance_requirement"],17.5)
        self.assertTrue(r["below_or_at_requirement"])
    def test_stat_diagnostics(self):
        self.assertAlmostEqual(pair_correlation([1,2,3],[3,2,1]),-1)
        self.assertAlmostEqual(empirical_quantile([0,10,20],.25),5)
        r=ar1_diagnostic([16,8,4,2,1])
        self.assertAlmostEqual(r["lag_coefficient"],.5)
        self.assertAlmostEqual(r["conditional_half_life_periods"],1)
    def test_backtest_no_same_close_leak(self):
        self.assertAlmostEqual(long_flat_backtest([100,200,100],[1,0,0])["total_return"],-.5)
        self.assertAlmostEqual(long_flat_backtest([100,200,100],[0,1,0])["total_return"],0)
        self.assertAlmostEqual(long_flat_backtest([100,200,100],[1,0,0],.01)["total_return"],.5*.99**2-1)
    def test_reject_invalid(self):
        for f in [lambda: population_share(10,12), lambda: reverse_dcf(100,.02,.03,5),
                  lambda: bond_metrics(100,.03,10,-1),lambda: position_size(100,100,110),
                  lambda: summary_stats([float("nan"),1]),lambda: portfolio_periods([.5,.6],[[0,0],[0,0]])]:
            with self.assertRaises(ValueError): f()

if __name__ == "__main__":
    unittest.main()
