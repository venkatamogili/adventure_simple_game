import unittest
from src.game import Game
from src.commands import Command

class TestGame(unittest.TestCase):

    def setUp(self):
        self.game = Game()

    def test_initial_game_state(self):
        self.assertEqual(self.game.state, 'not started')

    def test_start_game(self):
        self.game.start()
        self.assertEqual(self.game.state, 'in progress')

    def test_process_command(self):
        self.game.start()
        command = Command('move', 'north')
        self.game.process_command(command)
        self.assertIn('You moved north', self.game.output)

    def test_invalid_command(self):
        self.game.start()
        command = Command('invalid', '')
        with self.assertRaises(ValueError):
            self.game.process_command(command)

if __name__ == '__main__':
    unittest.main()