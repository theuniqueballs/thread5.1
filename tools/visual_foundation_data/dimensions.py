# -*- coding: utf-8 -*-
"""Visual Foundation — Измерения A1–A8 (WP-1, THREAD5.2a Phase 2).

Восемь фундаментальных визуальных измерений (директива ILON THREAD5.2a
PART IV §2.2.1; комплект фазы 1, Док 1 §1). Каждое измерение —
космологический слой каталога механик (data/visual-foundation/mechanics.json);
существующие реестры остаются владельцами своих данных — здесь только
определения и маппинг (reference structure, не вторая копия реестров).
"""

DIMENSIONS = [
    dict(
        id="A1", name="Анатомия и конструкция тела",
        name_en="Anatomy and Body Construction",
        definition="Пропорции, строение тела, вес, баланс, поведение мышц и "
                   "мягких тканей, анатомическая выразительность и деформация "
                   "под контактом/движением.",
        registry_map={
            "bodytypes": "thread5/specs/bodytypes.json (24 типа, оси типажа)",
            "body_law": "thread5/specs/body.json (NATURAL v2, visibility_law)",
            "species": "data/species.json (74 расы — анатомия как планировочное измерение)",
            "carriers_body": "thread5/specs/carriers.json classes A/B/C/S/M/I (BODY/PHYSICS)",
            "characters": "data/characters.json + appearance-locks.json (канон тел)",
        },
        pos_fields=["body"],
    ),
    dict(
        id="A2", name="Поза и пространственная геометрия",
        name_en="Pose and Spatial Geometry",
        definition="Жест, позо-семьи, механика суставов, ориентация тела, "
                   "асимметрия, силуэт, движение, взаимодействия персонажей "
                   "(парные позы, процесс-цепочки).",
        registry_map={
            "poses": "thread5/specs/poses.json (586 PL, семьи, preferred_cams)",
            "y_cards": "thread5/specs/camera.json y_cards (617; поза-компонент сборки)",
            "carrier_position": "thread5/specs/carriers.json classes E/L/U/F (POSITION)",
            "ab_layer": "core/ab.py (A-архетипы × B-позы)",
            "process_poses": "data/visual-foundation/dictionaries.json (процесс-цепочки, WP-4)",
        },
        pos_fields=["action"],
    ),
    dict(
        id="A3", name="Механика одежды",
        name_en="Clothing Mechanics",
        definition="Конструкция, посадка, натяжение, сжатие, растяжение, "
                   "складки, смещение вещей, слои, прозрачность и "
                   "взаимодействие одежда×тело.",
        registry_map={
            "carriers_fabric": "thread5/specs/carriers.json classes W/E/L/U (FABRIC/POSITION)",
            "closet": "thread5/specs/closet.json (CL-коды, 121 предмет, 13 полок)",
            "dresser": "thread5/specs/dresser.json (каналы/состояния, gar_f)",
            "folds": "data/visual-foundation/dictionaries.json (7 семей складок, WP-4)",
        },
        pos_fields=["wardrobe", "weave"],
    ),
    dict(
        id="A4", name="Материалы и поверхности",
        name_en="Materials and Surfaces",
        definition="Ткань/латекс/кожа/стекло/металл и другие поверхности; "
                   "отражательная способность, шероховатость, прозрачность, "
                   "преломление, смачиваемость, текстура.",
        registry_map={
            "material_light": "data/visual-foundation/material-light.json (WP-4)",
            "carriers": "thread5/specs/carriers.json (sheer_family, deg-лестница)",
            "techniques_cat_b": "data/rplus-calibration/techniques.json (категория B — материалы)",
        },
        pos_fields=["wardrobe", "style"],
    ),
    dict(
        id="A5", name="Свет и цвет",
        name_en="Lighting and Colour",
        definition="Направление света, жёсткость, спад, тень, ambient "
                   "occlusion, отклик кожи, цветовые отношения, температура "
                   "и логика акцентов.",
        registry_map={
            "lights": "thread5/specs/lights.json (LT01–16, свет-поведение)",
            "palettes": "thread5/specs/palettes.json (335, sd_fragment + accent1/2)",
            "light_law": "thread5/docs/LAWS.md §14 (тип, не прибор); ars/04-EARTH (закон света)",
            "palette_skin_law": "LAWS §18 (В36 палитра ≠ кожа)",
        },
        pos_fields=["scene", "style"],
    ),
    dict(
        id="A6", name="Композиция и камера",
        name_en="Composition and Camera",
        definition="Дистанция, ракурс, перспектива, фокальная иерархия, "
                   "рамка, кроп, глубина, связь камера×поза, читаемость "
                   "силуэта.",
        registry_map={
            "camera": "thread5/specs/camera.json (D1–8 × A01–16 × F1–8, y_assembly)",
            "crop": "data/visual-foundation/crop-framing.json (WP-4)",
            "camera_law": "LAWS §13 (B9 камера-первая)",
            "composition_manual": "thread5/docs/COMPOSITION-MANUAL.md этапы B/D",
        },
        pos_fields=["camera"],
    ),
    dict(
        id="A7", name="Выражение и визуальная актёрская игра",
        name_en="Expression and Visual Acting",
        definition="Мимика, взгляд, рот, жесты, язык тела, эмоциональная "
                   "согласованность и взаимодействие персонажа со сценой.",
        registry_map={
            "expression": "data/visual-foundation/expression.json (WP-4, до-ahegao семья)",
            "beats": "core/quality.py BEAT_POOL (10 драм-битов)",
            "affects": "recipe.affect_ref концептов (слова-аффекты)",
            "carriers_h": "thread5/specs/carriers.json class H (Reaction & Physiology)",
        },
        pos_fields=["style", "action"],
    ),
    dict(
        id="A8", name="Объекты, среда и контекст",
        name_en="Objects, Environment and Context",
        definition="Реквизит, точки контакта, структура сцены, "
                   "окружение-поддержка, стаффинг, нарративные подсказки и "
                   "взаимодействия персонаж×объект×среда.",
        registry_map={
            "marks": "thread5/specs/marks.json (метки-предметы)",
            "theme_words": "contract.theme.theme_words (легальные предметы/never)",
            "prop_guards": "data/negative-base.json prop_guards/neck_shoulder_prop_guards",
            "contact": "data/visual-foundation/contact-mechanics.json (WP-4)",
            "niche": "thread5/docs/NICHE.md (жанровый атлас среды)",
        },
        pos_fields=["scene"],
    ),
]
