"""Check documented factors in the seven-row source of the pair (13, 29)."""

from ast import literal_eval
from bisect import bisect_left, bisect_right
from collections import Counter
from fractions import Fraction
from math import isqrt, prod
from pathlib import Path
from runpy import run_path
from subprocess import run


DIRECTORY = Path(__file__).parent
LAYER = run_path(str(DIRECTORY / 'erdos1052-fermat-five-layer-budget.py'))
MINIMUM_PRIME = 123_000_000
INPUT_PRODUCT = 641**2 * 5**4 * 61
MAXIMUM_OUTPUT = 128 * 3 * 7 * 11**2 * 13 * 29
FIXED = {3, 7, 11, 13, 29}
SEEDED = {5, 61, 641}
FLOORS = {17: 3, 19: 4}
# Candidate factors from the Cunningham Project main tables, 29 November
# 2026, Table 5+, and FactorDB. Every factor is proved prime below.
FACTORS = {
    263: (
        4_732_879_447_956_367_560_040_127,
        72_214_204_545_848_874_937_749_773_069,
    ),
    269: (
        93_386_204_629,
        15_538_110_699_419_449,
    ),
    277: (
        1_490_305_991_985_489_901,
        126_388_159_761_055_343_234_292_253_502_483,
    ),
    283: (
        10_794_921_762_136_794_464_572_609,
        30_179_284_347_246_492_551_575_903_205_690_040_477_057_659_950_513_333_027_154_449_865_801,
    ),
    307: (
        11_025_070_531_745_749,
        814_616_586_610_803_721,
    ),
    311: (
        27_920_959_867,
        508_715_203_947_869_243_644_884_276_021_265_065_029_502_587,
    ),
    313: (
        4_321_661_135_227_604_368_687,
        90_107_330_782_710_173_585_723_984_396_630_473_536_745_919_968_792_358_417_711_960_610_369_521,
    ),
    317: (
        172_992_716_783_529_233_443,
        3_620_382_004_977_001_942_052_983,
    ),
    331: (
        35_098_027_085_436_321_411_407,
        int(
            '1470321160316895871831995908498041192968683242131981596118681209794393121195'
            '95150567'
        ),
    ),
    337: (
        99_347_042_703_101,
        8_681_942_880_812_709_284_936_701,
    ),
    349: (
        8_942_070_323,
        699_603_551_730_901,
    ),
    353: (
        1_492_860_183_629,
        int(
            '3110977476807479873331891946599093216387995276882967638380412812102183641669'
            '312458665059833729'
        ),
    ),
    367: (
        73_219_364_069,
        70_057_995_652_034_894_429,
    ),
    373: (
        855_947_877_694_729,
        3_402_270_307_745_780_791_746_163,
    ),
    379: (
        37_850_067_509,
        1_343_210_014_472_411_202_426_336_065_918_923,
    ),
    401: (
        68_860_956_180_521_243,
        333_064_937_028_925_224_769_589,
    ),
    409: (
        567_508_524_694_081,
        int(
            '1794252237017186898353938372471662863527410721640311206364322335915895713889'
            '40800769444701690976543908944390697369214917439022818121'
        ),
    ),
    419: (
        281_595_692_549,
        79_779_766_571_538_167_749,
    ),
    421: (
        205_114_040_909,
        2_670_138_546_849_776_123_377_091_323,
    ),
    431: (
        1_299_045_235_662_270_036_905_137_300_245_416_244_853_020_592_140_901_344_547_400_241_471_574_661,
        int(
            '1073476035210108060345298839146601262936862409775602269047975567455300021963'
            '4801495349068959153581761'
        ),
    ),
    433: (
        59_838_112_849,
        137_082_542_813_711_740_361,
    ),
    439: (
        662_755_721_911_092_119_744_737_643_749_343_823_193_619_423_487_281,
        int(
            '7268451434917399521151552444508514092386046254391334665385615607945185675094'
            '9074523'
        ),
    ),
    443: (
        58_799_821_946_580_083_201_519_815_867,
        int(
            '6774184603024253845885673240402647928154309269458248325835965099144320750840'
            '7922949480467163503'
        ),
    ),
    449: (
        248_636_782_340_798_457_034_945_031_270_021,
        int(
            '6594765778927713998910999070926922972491402232296238913061184601331459422620'
            '91148064858750118672916742591021'
        ),
    ),
    457: (
        168_077_755_969,
        int(
            '1172201083781264903817621512188166840920664445285116890430535282609650233519'
            '80155831635995424109'
        ),
    ),
    461: (
        57_776_275_545_721,
        int(
            '1252269060393275676742144687244516715406793129638110672150686685818405255857'
            '1988454332001178556637872634259174998498907'
        ),
    ),
    463: (
        33_684_664_003,
        58_350_359_323,
    ),
    467: (
        5_458_604_475_996_540_934_416_287,
        530_481_237_780_471_205_625_505_210_196_183_416_842_092_199_646_460_837_093_943,
    ),
    479: (
        363_424_007,
        124_567_972_643,
    ),
    487: (
        2_414_879_462_366_988_244_737_921_114_229,
        661_750_709_145_526_762_982_572_000_157_367_120_136_361,
    ),
    499: (
        731_235_661_820_267_173_253_289_476_481_600_895_823,
        int(
            '2072427425823270794347601657954457379879080283219351412336350197549410148811'
            '2583'
        ),
    ),
    503: (
        2_689_940_050_905_281,
        124_406_973_615_393_503_996_181_711_527,
    ),
    523: (
        52_398_344_961_841,
        151_306_706_505_561_078_363_159_820_026_981_229,
    ),
    541: (
        2_843_933_563_344_776_556_007,
        19_858_777_672_439_210_774_563_927,
    ),
    547: (
        6_831_397_797_068_883_781,
        4_544_685_586_647_174_925_709,
    ),
    563: (
        9_323_214_361_154_957_008_299_829_787,
        564_986_389_545_011_505_756_655_331_243,
    ),
    569: (
        204_895_386_461,
        156_041_182_331_463_343,
    ),
    577: (
        420_694_163,
        372_925_733_777_316_803,
    ),
    587: (
        17_929_436_009,
        75_407_054_846_965_107_176_453_182_924_071_524_064_919_891_284_953_982_108_240_829,
    ),
    593: (
        5_548_272_011_941,
        84_506_139_214_203_789_449_476_992_688_058_681,
    ),
    599: (
        139_310_629,
        85_442_245_966_895_381,
    ),
    601: (
        981_328_427,
        27_459_754_909,
    ),
    607: (
        11_765_178_134_313_787,
        1_852_679_471_960_340_421,
    ),
    617: (
        254_943_167,
        100_871_213_614_727,
    ),
    631: (
        969_906_519_707,
        9_145_649_838_265_239_490_483,
    ),
    647: (
        31_263_919_108_663,
        1_173_518_955_157_077_608_721_733_229,
    ),
    673: (
        1_781_758_590_298_369,
        24_742_118_764_506_057_287_807_201,
    ),
    677: (
        206_148_258_847,
        41_793_075_788_751_108_577_289_759_753_023,
    ),
    683: (
        10_965_769_901,
        1_741_117_754_318_351_294_395_429,
    ),
    709: (
        844_121_221,
        762_742_255_222_908_265_049,
    ),
    733: (
        22_174_790_767,
        6_502_972_242_057_829_780_289,
    ),
    739: (
        1_455_507_640_854_125_220_537_681_114_343_885_303,
        1_693_020_750_742_526_593_644_201_936_003_575_641,
    ),
    751: (
        3_858_523_849,
        128_296_856_125_241,
    ),
    809: (
        2_575_606_779_461,
        184_958_099_981_098_974_089_515_813_045_183,
    ),
    811: (
        2_849_613_401_645_355_781,
        4_518_573_715_691_998_302_481_626_751_346_378_975_489,
    ),
    821: (
        702_470_382_175_301,
        1_164_669_423_712_355_089,
    ),
    823: (
        25_758_122_321,
        12_191_778_353_701_815_523,
    ),
    839: (
        203_019_992_742_683,
        2_343_848_479_720_017_838_679_139_670_712_723,
    ),
    857: (
        13_606_020_370_610_830_356_782_037_623,
        713_756_143_783_379_135_245_655_647_499_287_709,
    ),
    859: (
        780_573_301,
        2_421_771_829,
    ),
}


def floor_root(value, exponent):
    if exponent == 2:
        return isqrt(value)
    lower, upper = 0, 1 << ((value.bit_length() + exponent - 1) // exponent)
    while lower + 1 < upper:
        middle = (lower + upper) // 2
        if middle**exponent <= value:
            lower = middle
        else:
            upper = middle
    return lower


def visible_abundance_bounds(large_rows):
    abundance = LAYER['PAIR']['ABUNDANCE']
    extra = abundance(5**257) * abundance((MINIMUM_PRIME + 1)**2)**large_rows
    intervals = [(abundance(61**exponent), abundance(61**exponent)) for exponent in range(2, 9)]
    intervals.append((Fraction(1), abundance(61**9)))
    bounds = []
    for lower, upper in intervals:
        for minimum_seed, maximum_seed in ((abundance(641**4), abundance(641**4)),
                                           (Fraction(1), abundance(641**6))):
            lo = lower * minimum_seed
            hi = upper * maximum_seed * extra
            bounds.append((lo.numerator * INPUT_PRODUCT, lo.denominator * 128,
                           hi.numerator * INPUT_PRODUCT, hi.denominator * 128))
    return bounds


def output_windows():
    assert MAXIMUM_OUTPUT < MINIMUM_PRIME
    return (output for output in range(INPUT_PRODUCT // 128 + 1, MAXIMUM_OUTPUT)
            if output % 2 and output % 3 == 0 and all(output % p for p in SEEDED))


def verify_three_large_recipients():
    """In a seven-row source, three such recipients leave no possible fourth row."""
    bounds = visible_abundance_bounds(3)
    forbidden = FIXED | SEEDED

    for output in output_windows():
        for lo_num, lo_den, hi_num, hi_den in bounds:
            lo_gap = output * lo_den - lo_num
            if lo_gap <= 0:
                continue
            hi_gap = output * hi_den - hi_num
            assert hi_gap > 0, (output, 'unbounded interval for the last ordinary row')
            lower = (lo_num + lo_gap - 1) // lo_gap
            upper = hi_num // hi_gap
            if lower > upper:
                continue
            for exponent in range(2, upper.bit_length()):
                first = max(3, floor_root(lower - 1, exponent) + 1)
                last = floor_root(upper, exponent)
                for prime in range(first, last + 1):
                    if prime in forbidden or output % prime == 0 or exponent < FLOORS.get(prime, 2):
                        continue
                    value = prime**exponent
                    if value % 4 != 1 or (value + 1) % 3 == 0:
                        continue
                    assert LAYER['FACTOR'](prime) != {prime: 1}, (output, value, prime, exponent)


def verify_two_large_rows():
    """Reconstruct both ordinary rows, then test their successor recipients."""
    bounds = visible_abundance_bounds(2)
    forbidden = FIXED | SEEDED
    limits = []
    for output in output_windows():
        for lo_num, lo_den, hi_num, hi_den in bounds:
            lo_gap = output * lo_den - lo_num
            if lo_gap <= 0:
                continue
            hi_gap = output * hi_den - hi_num
            assert hi_gap > 0, (output, 'unbounded first row')
            low = (lo_num + lo_gap - 1) // lo_gap
            high = 2 * output * hi_den // hi_gap - 1
            if low <= high:
                limits.append((output, low, high, lo_num, lo_den, hi_num, hi_den))

    maximum = max(high for _, _, high, *_ in limits)
    powers = []
    for prime in range(3, isqrt(maximum) + 1, 2):
        if prime in forbidden or LAYER['FACTOR'](prime) != {prime: 1}:
            continue
        value = prime**FLOORS.get(prime, 2)
        while value <= maximum:
            if value % 4 == 1 and (value + 1) % 3:
                powers.append((value, prime))
            value *= prime
    powers.sort()
    values = [value for value, _ in powers]
    candidates = set()
    for output, low, high, lo_num, lo_den, hi_num, hi_den in limits:
        for value, prime in powers[bisect_left(values, low):bisect_right(values, high)]:
            if output % prime == 0:
                continue
            lo_gap = output * lo_den * value - lo_num * (value + 1)
            if lo_gap <= 0:
                continue
            hi_gap = output * hi_den * value - hi_num * (value + 1)
            assert hi_gap > 0, (output, value, 'unbounded second row')
            lower = max(value + 1, (lo_num * (value + 1) + lo_gap - 1) // lo_gap)
            upper = hi_num * (value + 1) // hi_gap
            if lower > upper:
                continue
            for exponent in range(2, upper.bit_length()):
                first = max(3, floor_root(lower - 1, exponent) + 1)
                last = floor_root(upper, exponent)
                for other in range(first, last + 1):
                    if (other in forbidden or other == prime or output % other == 0
                            or exponent < FLOORS.get(other, 2)):
                        continue
                    second = other**exponent
                    if (second % 4 == 1 and (second + 1) % 3
                            and LAYER['FACTOR'](other) == {other: 1}):
                        candidates.add((output, value, second, prime, other))

    for output, value, second, prime, other in candidates:
        outgoing = Counter(LAYER['FACTOR'](output))
        recipients = Counter(LAYER['FACTOR']((value + 1) // 2)) + Counter(LAYER['FACTOR']((second + 1) // 2))
        if any(recipients[p] > outgoing[p] for p in FIXED):
            continue
        unhosted = recipients.keys() - SEEDED - {prime, other} - outgoing.keys()
        assert any(p < MINIMUM_PRIME for p in unhosted), (output, value, second)
        # Also exclude the variant with one arbitrary donor base and one
        # known large prime above 10^100. That donor cannot host two bases.
        assert sum(p < 10**100 for p in unhosted) >= 2, (output, value, second)
    return len(candidates)


def strip_small_factors(exponent, remaining):
    # Every prime divisor of (5^r + 1)/6 is 1 modulo 2r for these prime r.
    for divisor in range(2 * exponent + 1, MINIMUM_PRIME + 1, 2 * exponent):
        while remaining % divisor == 0:
            remaining //= divisor
    return remaining


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    values = []
    for exponent, factors in FACTORS.items():
        assert 257 <= exponent <= 874 and LAYER['FACTOR'](exponent) == {exponent: 1}
        assert len(set(factors)) == 2 and min(factors) > MINIMUM_PRIME
        block = (5**exponent + 1) // 6
        assert block % prod(factors) == 0
        remaining = block
        for factor in factors:
            while remaining % factor == 0:
                remaining //= factor
        assert strip_small_factors(exponent, remaining) > 1, exponent
        values.extend(factors)

    eligible = {r for r in range(257, 875) if LAYER['FACTOR'](r) == {r: 1}}
    assert len(eligible) == 96
    special = {293, 347}
    assert special <= eligible - FACTORS.keys()
    for exponent in sorted(eligible - FACTORS.keys()):
        block = (5**exponent + 1) // 6
        remaining = strip_small_factors(exponent, block)
        assert remaining > MINIMUM_PRIME
        if exponent in special:
            assert remaining > 10**100 and block % remaining**2 != 0
            assert 5**1004 < 3**2000
            assert all(pow(seed, power, remaining) != remaining - 1
                       for seed in (61, 641) for power in range(1, 2000))
            values.append(remaining)
            continue
        assert pow(2, remaining - 1, remaining) != 1, exponent
        for power in range(2, remaining.bit_length()):
            if (MINIMUM_PRIME + 1)**power > remaining:
                break
            assert floor_root(remaining, power)**power != remaining, (exponent, power)

    expression = f'v={values};print(vector(#v,i,isprime(v[i])))\n'
    result = run(['gp', '-fq', '-s', '134217728'], input=expression, text=True, capture_output=True, check=True)
    assert literal_eval(result.stdout) == [1] * len(values), result.stderr
    verify_three_large_recipients()
    print(f'Excluded {len(FACTORS)} exponents in the seven-row source:', ', '.join(map(str, FACTORS)))
    assert verify_two_large_rows() == 32
    print('No seven-row proper source has a prime exponent at least 257 on 5.')


if __name__ == '__main__':
    verify()
