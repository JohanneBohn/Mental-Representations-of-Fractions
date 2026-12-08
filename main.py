"""Run Experiment 1 or Experiment 2 with Expyriment."""

import random

import expyriment as xpy

from blocks import build_blocks
from config import (
    BLACK,
    BLANK_MS,
    BREAK_TEXT,
    DATA_VARIABLE_NAMES,
    DEVELOP_MODE,
    DIFFERENT_KEY,
    END_TEXT,
    EXPERIMENT_NAME,
    EXPERIMENT_VERSION,
    FIRST_FRACTION_MS,
    FIXATION_MS,
    ITI_MS,
    MAX_RESPONSE_MS,
    READY_TEXT,
    SAME_KEY,
    SECOND_BLANK_MS,
    TEXT_GREY,
    WHITE,
)
from stimuli import init_stimuli, make_trial_stimuli


K_SAME = getattr(xpy.misc.constants, f"K_{SAME_KEY}")
K_DIFFERENT = getattr(xpy.misc.constants, f"K_{DIFFERENT_KEY}")
K_SPACE = xpy.misc.constants.K_SPACE


def show_block_instructions(exp, block, block_number):
    """Show the rule of the upcoming block and wait for SPACE."""

    text = block["instructions"] + "\n\n" + READY_TEXT
    if block_number == 2:
        text = BREAK_TEXT + "\n\n" + text

    screen = xpy.stimuli.TextScreen(
        heading=f"Bloc {block_number}",
        text=text,
        text_colour=TEXT_GREY,
        background_colour=WHITE,
    )
    screen.present()
    exp.keyboard.wait(keys=[K_SPACE])


def run_trial(exp, common_stimuli, trial):
    """Present one trial and return the key and response time."""

    # Loading happens before the timed sequence.
    trial_stimuli = make_trial_stimuli(xpy, trial, EXPERIMENT_VERSION)

    common_stimuli["fixation"].present()
    exp.clock.wait(FIXATION_MS)

    common_stimuli["blank"].present()
    exp.clock.wait(BLANK_MS)

    if EXPERIMENT_VERSION == 1:
        trial_stimuli[0].present()
    else:
        trial_stimuli[0].present()
        exp.clock.wait(FIRST_FRACTION_MS)
        common_stimuli["blank"].present()
        exp.clock.wait(SECOND_BLANK_MS)
        trial_stimuli[1].present()

    key, rt_ms = exp.keyboard.wait(
        keys=[K_SAME, K_DIFFERENT],
        duration=MAX_RESPONSE_MS,
    )

    for stimulus in trial_stimuli:
        stimulus.unload()

    common_stimuli["blank"].present()
    exp.clock.wait(ITI_MS)

    return key, rt_ms


def save_trial_data(exp, block, trial, trial_number, key, rt_ms):
    """Interpret the response and save one row of data."""

    if key == K_SAME:
        answer = "same"
    elif key == K_DIFFERENT:
        answer = "different"
    else:
        answer = "timeout"

    larger = trial["larger"]
    if EXPERIMENT_VERSION == 1:
        larger = {"first": "left", "second": "right"}.get(larger, larger)

    fraction_1 = f"{trial['fraction_1'][0]}/{trial['fraction_1'][1]}"
    fraction_2 = f"{trial['fraction_2'][0]}/{trial['fraction_2'][1]}"

    exp.data.add(
        [
            EXPERIMENT_VERSION,
            block["name"],
            trial_number,
            trial["pair_type"],
            trial["correct_answer"],
            answer,
            int(answer == trial["correct_answer"]),
            key,
            rt_ms,
            fraction_1,
            fraction_2,
            trial["image_1"]["name"],
            trial["image_2"]["name"],
            larger,
        ]
    )
    exp.data.save()


def main():
    if DEVELOP_MODE:
        xpy.control.set_develop_mode(True)

    exp = xpy.design.Experiment(
        name=f"{EXPERIMENT_NAME} - Experiment {EXPERIMENT_VERSION}",
        background_colour=WHITE,
        foreground_colour=BLACK,
    )
    exp.data_variable_names = DATA_VARIABLE_NAMES
    xpy.control.initialize(exp)

    common_stimuli = init_stimuli(xpy)

    xpy.control.start(skip_ready_screen=True)

    # The participant number makes the randomization reproducible.
    rng = random.Random(exp.subject)
    blocks = build_blocks(rng)

    for block_number, block in enumerate(blocks, start=1):
        show_block_instructions(exp, block, block_number)

        for trial_number, trial in enumerate(block["trials"], start=1):
            key, rt_ms = run_trial(exp, common_stimuli, trial)
            save_trial_data(
                exp, block, trial, trial_number, key, rt_ms
            )

    xpy.control.end(goodbye_text=END_TEXT, goodbye_delay=3000)


if __name__ == "__main__":
    main()
