import unittest

from python_internals_lab.modules import LABS


class CurriculumTests(unittest.TestCase):
    def test_all_sixteen_modules_are_registered_in_order(self):
        self.assertEqual([lab.number for lab in LABS], list(range(1, 17)))

    def test_every_module_has_experiments_and_challenges(self):
        for lab in LABS:
            with self.subTest(module=lab.number):
                self.assertGreaterEqual(len(lab.experiments), 2)
                self.assertGreaterEqual(len(lab.challenges), 2)

    def test_every_experiment_runs(self):
        for lab in LABS:
            for experiment in lab.experiments:
                with self.subTest(module=lab.number, experiment=experiment.title):
                    self.assertIsNotNone(experiment.run())


if __name__ == "__main__":
    unittest.main()

