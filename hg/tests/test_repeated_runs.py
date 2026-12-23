"""A block repeated back to back is kept once, whatever else the sequence holds."""

import itertools

import pytest

from hg.duplicates import RemovedBlock, deduplicate_sequence, deduplicate_string_lines


def _dedupe(sequence, size=2):
    return deduplicate_sequence(sequence, min_block_size=size)


@pytest.mark.parametrize("times", [2, 3, 4, 7])
@pytest.mark.parametrize("unit", [[1, 2], [1, 2, 3], [1, 1, 2], [1, 2, 1, 3]])
@pytest.mark.parametrize("before, after", [([], []), ([8, 9], [7]), ([2], [3])])
def test_every_later_copy_is_removed_whole(unit, times, before, after):
    deduped, removed = _dedupe([*before, *unit * times, *after], size=len(unit))
    assert deduped == [*before, *unit, *after]
    assert len(removed) == times - 1
    assert all(sorted(b.block_items) == sorted(unit) for b in removed)


def test_a_run_starts_where_its_first_copy_does():
    assert _dedupe([2, *[1, 2] * 3, 1])[0] == [2, 1]  # that is [2, 1] * 4
    assert _dedupe([2, *[1, 2] * 3])[0] == [2, 1, 2]


def test_the_removed_blocks_are_the_copies():
    _, removed = _dedupe([1, 2] * 3)
    assert removed == [RemovedBlock(2, 2, [1, 2]), RemovedBlock(4, 2, [1, 2])]


def test_a_header_repeated_in_a_text():
    header = "Home\nAbout\nContact"
    text = "\n".join([header, header, header, "Hello", header, "Bye"])
    final = deduplicate_string_lines(text, min_block_size=3, return_removed_blocks=False)
    assert final == header + "\nHello\nBye"


def test_an_unfinished_copy_smaller_than_a_block_stays():
    assert _dedupe([1, 2, 1, 2, 1])[0] == [1, 2, 1]
    assert _dedupe([1, 2, 3, 1, 2, 3, 1, 2])[0] == [1, 2, 3]


def test_copies_smaller_than_a_block_are_removed_together():
    deduped, removed = _dedupe([1, 2] * 5, size=5)
    assert deduped == [1, 2]
    assert removed == [RemovedBlock(2, 8, [1, 2] * 4)]
    assert _dedupe([1, 2] * 3, size=5)[0] == [1, 2] * 3  # only 4 items to remove
    assert _dedupe([0] * 20, size=5)[0] == _dedupe([0] * 6, size=5)[0] == [0]


def test_no_block_is_smaller_than_asked_for():
    part = ["head", "about", "contact", ""]
    deduped, removed = _dedupe([*part * 3, "hello"], size=5)
    assert deduped == [*part, "hello"]
    assert removed == [RemovedBlock(4, 8, part * 2)]
    deduped, removed = _dedupe([*part * 2, *part[:3], "hello"], size=5)
    assert deduped == [*part, "hello"]
    assert removed == [RemovedBlock(4, 7, part + part[:3])]


@pytest.mark.parametrize("gaps", itertools.product(range(4), repeat=3))
def test_a_menu_is_kept_once_whatever_the_blank_lines_after_it(gaps):
    menu = ["home", "about", "contact"]
    text = [line for gap in gaps for line in [*menu, *[""] * gap]]
    assert _dedupe([*text, "hello"])[0].count("home") == 1


def test_a_run_reaches_back_before_the_first_repeated_block():
    assert _dedupe([0, 0, 0, 1, 0, 0, 0, 1])[0] == [0, 1]


def test_a_large_block_with_a_run_in_it_is_removed_whole():
    block = [5, 1, 2, 1, 2, 1, 2, 6]
    assert _dedupe([*block, 9, *block])[0] == [5, 1, 2, 6, 9]


@pytest.mark.parametrize("size", [1, 2, 3])
def test_nothing_is_lost_and_what_is_removed_was_there_before(size):
    for length in range(9):
        for sequence in itertools.product("abc", repeat=length):
            sequence = list(sequence)
            deduped, removed = _dedupe(sequence, size)
            gone = {i for b in removed for i in range(b.removed_start, b.removed_start + b.length)}
            assert len(gone) == sum(b.length for b in removed)
            assert all(b.length >= size for b in removed)
            assert deduped == [x for i, x in enumerate(sequence) if i not in gone]
            assert set(deduped) == set(sequence)
            for b in removed:
                copy = sequence[b.removed_start : b.removed_start + b.length]
                assert copy == b.block_items
                before = sequence[: b.removed_start + b.length - 1]
                assert any(before[i : i + b.length] == copy for i in range(b.removed_start))
