import unittest

import adventure


class AdventureStoryTests(unittest.TestCase):
    def test_every_choice_leads_to_an_existing_scene(self):
        for scene_id, scene in adventure.SCENES.items():
            for choice, (_, target_scene) in scene["choices"].items():
                with self.subTest(scene=scene_id, choice=choice):
                    self.assertIn(target_scene, adventure.SCENES)

    def test_every_ending_is_reachable(self):
        reachable = set()
        scenes_to_visit = [adventure.START_SCENE]

        while scenes_to_visit:
            scene_id = scenes_to_visit.pop()
            if scene_id in reachable:
                continue
            reachable.add(scene_id)
            for _, target_scene in adventure.SCENES[scene_id]["choices"].values():
                scenes_to_visit.append(target_scene)

        for ending in adventure.ENDINGS:
            with self.subTest(ending=ending):
                self.assertIn(ending, reachable)

    def test_story_has_at_least_eight_scenes_and_three_endings(self):
        self.assertGreaterEqual(len(adventure.SCENES), 8)
        self.assertGreaterEqual(len(adventure.ENDINGS), 3)

    def test_wrong_choice_is_rejected(self):
        responses = iter(["wrong", "1", "1", "1"])
        output = []

        adventure.play_game(
            input_func=lambda _: next(responses),
            output_func=output.append,
        )

        self.assertTrue(
            any("Invalid choice" in message for message in output),
            output,
        )

    def test_play_again_prompt_rejects_invalid_response(self):
        responses = iter(["maybe", "n"])
        output = []

        should_play_again = adventure.ask_to_play_again(
            input_func=lambda _: next(responses),
            output_func=output.append,
        )

        self.assertFalse(should_play_again)
        self.assertTrue(
            any("Please enter y or n" in message for message in output),
            output,
        )


if __name__ == "__main__":
    unittest.main()
