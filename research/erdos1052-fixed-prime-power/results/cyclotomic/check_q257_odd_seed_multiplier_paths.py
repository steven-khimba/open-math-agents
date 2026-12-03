from math import isqrt


Q = 257

CERTIFICATES = [
    (3, ('square', (97,), 7)),
    (5, ('negative', (4278255361, 2139127681, 101))),
    (7, ('negative', (5153,))),
    (11, ('negative', (229153, 114577, 59))),
    (17, ('negative', (383521, 113))),
    (19, ('negative', (27361, 13681, 6841, 11))),
    (29, ('negative', (929,))),
    (31, ('duplicate', (8929, 5), (8929, 19, 5))),
    (37, ('negative', (80513,))),
    (43, ('negative', (4129, 59))),
    (53, ('negative', (1697,))),
    (67, ('negative', (4289,))),
    (89, ('duplicate', (290497, 11173, 37, 19), (290497, 11173, 151, 19))),
    (97, ('negative', (782209, 11))),
    (101, ('negative', (203617, 1669, 167))),
    (103, ('negative', (19777, 11))),
    (107, ('negative', (1489441, 744721, 11))),
    (113, ('negative', (3617,))),
    (131, ('negative', (1211489,))),
    (163, ('negative', (41729,))),
    (173, ('negative', (166081, 11863, 1483, 53))),
    (191, ('negative', (6113,))),
    (193, ('negative', (37057, 2647, 331, 83))),
    (211, ('negative', (94529,))),
    (223, ('negative', (784961,))),
    (227, ('negative', (50849,))),
    (229, ('negative', (43969, 4397))),
    (233, ('negative', (7457,))),
    (239, ('negative', (7649,))),
    (263, ('negative', (58913,))),
    (277, ('negative', (17729,))),
    (317, ('negative', (40577,))),
    (331, ('negative', (275393,))),
    (353, ('negative', (33889, 3389))),
    (359, ('negative', (11489,))),
    (373, ('negative', (23873,))),
    (383, ('negative', (122561,))),
    (389, ('negative', (149377, 3931, 983))),
    (397, ('negative', (38113, 17))),
    (409, ('negative', (261761,))),
    (419, ('square', (80449,), 5)),
    (443, ('negative', (14177,))),
    (449, ('negative', (129313, 41))),
    (457, ('negative', (131617, 65809, 6581))),
    (463, ('negative', (118529,))),
    (479, ('negative', (15329,))),
    (487, ('negative', (451937,))),
]


def is_prime(value):
    return value > 1 and all(value % divisor for divisor in range(2, isqrt(value) + 1))


def verify_path(ell, path):
    assert all(p != Q and is_prime(p) for p in path)
    assert pow(2, 8*ell, path[0]) == path[0]-1
    assert all((parent+1) % child == 0 for parent, child in zip(path, path[1:]))


def verify(ell, certificate):
    assert is_prime(ell) and ell > 2
    kind, path, *extra = certificate
    verify_path(ell, path)
    if kind == "negative":
        assert not extra and path[-1] % 3 == 2 and path[-1] != 5
    elif kind == "square":
        (prime,) = extra
        assert prime != Q and is_prime(prime) and (path[-1]+1) % prime**2 == 0
    else:
        assert kind == "duplicate"
        (other,) = extra
        verify_path(ell, other)
        assert path[-1] == other[-1] and path[-2] != other[-2]


if __name__ == "__main__":
    for ell, certificate in CERTIFICATES:
        verify(ell, certificate)
    assert len({ell for ell, _ in CERTIFICATES}) == len(CERTIFICATES)
    print("verified odd multipliers", [ell for ell, _ in CERTIFICATES])
    print("total", len(CERTIFICATES))
