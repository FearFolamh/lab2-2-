# ================== ЭКСПЕРТНАЯ СИСТЕМА: ДИАГНОСТИКА ИНТЕРНЕТА ==================

class ExpertSystem:
    def __init__(self):
        self.rules = [
            {
                'condition': lambda f: f.get('no_internet') and not f.get('wifi_icon'),
                'action': lambda f: f.update({'diagnosis': 'Нет подключения: не найден Wi-Fi адаптер или драйвер'})
            },
            {
                'condition': lambda f: f.get('no_internet') and f.get('wifi_icon') and not f.get('wifi_connected'),
                'action': lambda f: f.update({'diagnosis': 'Нет подключения: компьютер не подключён к сети Wi-Fi'})
            },
            {
                'condition': lambda f: f.get('wifi_connected') and not f.get('sites_open'),
                'action': lambda f: f.update({'diagnosis': 'Wi-Fi подключен, но сайты не открываются: проблема у провайдера'})
            },
            {
                'condition': lambda f: f.get('sites_open') and f.get('pages_slow'),
                'action': lambda f: f.update({'diagnosis': 'Интернет есть, но медленно: перегрузка сети или слабый сигнал'})
            },
            {
                'condition': lambda f: f.get('router_led_off'),
                'action': lambda f: f.update({'diagnosis': 'Роутер не получает питание'})
            },
            {
                'condition': lambda f: f.get('router_led_blinking') and f.get('restart_helped'),
                'action': lambda f: f.update({'diagnosis': 'Помог перезапуск: временный сбой роутера'})
            },
            {
                'condition': lambda f: f.get('router_led_blinking') and not f.get('restart_helped'),
                'action': lambda f: f.update({'diagnosis': 'Перезапуск не помог: возможна проблема у провайдера'})
            },
            {
                'condition': lambda f: f.get('only_phone_works') and not f.get('pc_works'),
                'action': lambda f: f.update({'diagnosis': 'Интернет есть только на телефоне: проблема в ОС или драйвере ПК'})
            },
            {
                'condition': lambda f: f.get('use_vpn') and f.get('sites_open') == False,
                'action': lambda f: f.update({'diagnosis': 'VPN блокирует подключение: отключите VPN'})
            },
            {
                'condition': lambda f: f.get('after_storm'),
                'action': lambda f: f.update({'diagnosis': 'После грозы: возможна поломка линии — звоните провайдеру'})
            },
            {
                'condition': lambda f: f.get('cable_damaged'),
                'action': lambda f: f.update({'diagnosis': 'Поврежден сетевой кабель — заменить'})
            },
            {
                'condition': lambda f: f.get('ping_google') == False and f.get('ping_router') == True,
                'action': lambda f: f.update({'diagnosis': 'Нет выхода в интернет: но доступ к роутеру есть — проблема провайдера'})
            },
            {
                'condition': lambda f: f.get('ping_router') == False,
                'action': lambda f: f.update({'diagnosis': 'Нет соединения с роутером — проблема локальной сети'})
            },
            {
                'condition': lambda f: f.get('dns_error'),
                'action': lambda f: f.update({'diagnosis': 'Ошибка DNS: смените DNS на 8.8.8.8'})
            },
            {
                'condition': lambda f: f.get('proxy_enabled'),
                'action': lambda f: f.update({'diagnosis': 'Включён прокси — выключите в настройках браузера/системы'})
            },
        ]

        self.facts = {}

    def ask_questions(self):
        print("=== Диагностика проблем с интернетом ===\n")

        questions = [
            ('no_internet', 'Интернет не работает вообще? (да/нет)'),
            ('wifi_icon', 'Есть ли значок Wi-Fi/сети в трее? (да/нет)'),
            ('wifi_connected', 'Компьютер подключён к Wi-Fi? (да/нет)'),
            ('sites_open', 'Открываются ли сайты? (да/нет)'),
            ('pages_slow', 'Страницы открываются очень медленно? (да/нет)'),
            ('router_led_off', 'Индикаторы на роутере не горят? (да/нет)'),
            ('router_led_blinking', 'Индикаторы на роутере мигают, как обычно? (да/нет)'),
            ('restart_helped', 'Помогала ли ранее перезагрузка роутера? (да/нет)'),
            ('only_phone_works', 'Интернет работает только на телефоне? (да/нет)'),
            ('pc_works', 'Интернет работает на ПК? (да/нет)'),
            ('use_vpn', 'Используете VPN? (да/нет)'),
            ('after_storm', 'Проблема появилась после грозы/скачка? (да/нет)'),
            ('cable_damaged', 'Сетевой кабель повреждён? (да/нет)'),
            ('ping_google', 'Пинг Google проходит? (да/нет)'),
            ('ping_router', 'Пинг роутера проходит (192.168.0.1)? (да/нет)'),
            ('dns_error', 'Появляется ошибка DNS? (да/нет)'),
            ('proxy_enabled', 'Включён системный/браузерный прокси? (да/нет)'),
        ]

        for key, q in questions:
            while True:
                a = input(q + " ").lower().strip()
                if a in ['да','нет']:
                    self.facts[key] = (a=='да')
                    break
                print("Ответьте 'да' или 'нет'")

    def infer(self):
        self.facts['diagnosis'] = 'Причина не выявлена — обратитесь к провайдеру'
        for rule in self.rules:
            if rule['condition'](self.facts):
                rule['action'](self.facts)
                break

    def display_results(self):
        print("\n" + "="*50)
        print("РЕЗУЛЬТАТ:")
        print(self.facts['diagnosis'])
        print("="*50)

    def run(self):
        self.ask_questions()
        self.infer()
        self.display_results()


# ================== ЗАПУСК ==================
if __name__ == "__main__":
    ExpertSystem().run()
