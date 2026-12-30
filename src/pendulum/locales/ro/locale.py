from pendulum.locales.ro.custom import translations as custom_translations


"""
ro locale file.

It has been generated automatically and must not be modified directly.
"""


locale = {
    'plural': lambda n: 'few' if (((not (0 == 0 and ((0 == 0)))) or (n == n and ((n == 0)))) or ((not (n == n and ((n == 1)))) and ((n % 100) == (n % 100) and (((n % 100) >= 1 and (n % 100) <= 19))))) else 'one' if ((n == n and ((n == 1))) and (0 == 0 and ((0 == 0)))) else 'other',
    'ordinal': lambda n: 'one' if (n == n and ((n == 1))) else 'other',
    'translations': {
        'days': {
            'abbreviated': {
                0: 'lun.',
                1: 'mar.',
                2: 'mie.',
                3: 'joi',
                4: 'vin.',
                5: 'sâm.',
                6: 'dum.',
            },
            'narrow': {
                0: 'L',
                1: 'M',
                2: 'M',
                3: 'J',
                4: 'V',
                5: 'S',
                6: 'D',
            },
            'short': {
                0: 'lu.',
                1: 'ma.',
                2: 'mi.',
                3: 'joi',
                4: 'vi.',
                5: 'sâ.',
                6: 'du.',
            },
            'wide': {
                0: 'luni',
                1: 'marți',
                2: 'miercuri',
                3: 'joi',
                4: 'vineri',
                5: 'sâmbătă',
                6: 'duminică',
            },
        },
        'months': {
            'abbreviated': {
                1: 'ian.',
                2: 'feb.',
                3: 'mar.',
                4: 'apr.',
                5: 'mai',
                6: 'iun.',
                7: 'iul.',
                8: 'aug.',
                9: 'sept.',
                10: 'oct.',
                11: 'nov.',
                12: 'dec.',
            },
            'narrow': {
                1: 'I',
                2: 'F',
                3: 'M',
                4: 'A',
                5: 'M',
                6: 'I',
                7: 'I',
                8: 'A',
                9: 'S',
                10: 'O',
                11: 'N',
                12: 'D',
            },
            'wide': {
                1: 'ianuarie',
                2: 'februarie',
                3: 'martie',
                4: 'aprilie',
                5: 'mai',
                6: 'iunie',
                7: 'iulie',
                8: 'august',
                9: 'septembrie',
                10: 'octombrie',
                11: 'noiembrie',
                12: 'decembrie',
            },
        },
        'units': {
            'year': {
                'one': '{0} an',
                'few': '{0} ani',
                'other': '{0} de ani',
            },
            'month': {
                'one': '{0} lună',
                'few': '{0} luni',
                'other': '{0} de luni',
            },
            'week': {
                'one': '{0} săptămână',
                'few': '{0} săptămâni',
                'other': '{0} de săptămâni',
            },
            'day': {
                'one': '{0} zi',
                'few': '{0} zile',
                'other': '{0} de zile',
            },
            'hour': {
                'one': '{0} oră',
                'few': '{0} ore',
                'other': '{0} de ore',
            },
            'minute': {
                'one': '{0} minut',
                'few': '{0} minute',
                'other': '{0} de minute',
            },
            'second': {
                'one': '{0} secundă',
                'few': '{0} secunde',
                'other': '{0} de secunde',
            },
            'microsecond': {
                'one': '{0} microsecundă',
                'few': '{0} microsecunde',
                'other': '{0} de microsecunde',
            },
        },
        'relative': {
            'year': {
                'future': {
                    'other': 'peste {0} de ani',
                    'one': 'peste {0} an',
                    'few': 'peste {0} ani',
                },
                'past': {
                    'other': 'acum {0} de ani',
                    'one': 'acum {0} an',
                    'few': 'acum {0} ani',
                },
            },
            'month': {
                'future': {
                    'other': 'peste {0} de luni',
                    'one': 'peste {0} lună',
                    'few': 'peste {0} luni',
                },
                'past': {
                    'other': 'acum {0} de luni',
                    'one': 'acum {0} lună',
                    'few': 'acum {0} luni',
                },
            },
            'week': {
                'future': {
                    'other': 'peste {0} de săptămâni',
                    'one': 'peste {0} săptămână',
                    'few': 'peste {0} săptămâni',
                },
                'past': {
                    'other': 'acum {0} de săptămâni',
                    'one': 'acum {0} săptămână',
                    'few': 'acum {0} săptămâni',
                },
            },
            'day': {
                'future': {
                    'other': 'peste {0} de zile',
                    'one': 'peste {0} zi',
                    'few': 'peste {0} zile',
                },
                'past': {
                    'other': 'acum {0} de zile',
                    'one': 'acum {0} zi',
                    'few': 'acum {0} zile',
                },
            },
            'hour': {
                'future': {
                    'other': 'peste {0} de ore',
                    'one': 'peste {0} oră',
                    'few': 'peste {0} ore',
                },
                'past': {
                    'other': 'acum {0} de ore',
                    'one': 'acum {0} oră',
                    'few': 'acum {0} ore',
                },
            },
            'minute': {
                'future': {
                    'other': 'peste {0} de minute',
                    'one': 'peste {0} minut',
                    'few': 'peste {0} minute',
                },
                'past': {
                    'other': 'acum {0} de minute',
                    'one': 'acum {0} minut',
                    'few': 'acum {0} minute',
                },
            },
            'second': {
                'future': {
                    'other': 'peste {0} de secunde',
                    'one': 'peste {0} secundă',
                    'few': 'peste {0} secunde',
                },
                'past': {
                    'other': 'acum {0} de secunde',
                    'one': 'acum {0} secundă',
                    'few': 'acum {0} secunde',
                },
            },
        },
        'day_periods': {
            'am': 'a.m.',
            'pm': 'p.m.',
            'midnight': 'miezul nopții',
            'noon': 'amiază',
            'morning1': 'dimineața',
            'afternoon1': 'după-amiaza',
            'evening1': 'seara',
            'night1': 'noaptea',
        },
        'week_data': {
            'min_days': 1,
            'first_day': 0,
            'weekend_start': 5,
            'weekend_end': 6,
        },
    },
    'custom': custom_translations
}
