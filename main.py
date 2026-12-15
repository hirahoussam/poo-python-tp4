from paiements import CarteBancaire, Crypto, PayPal, traiter_paiements


def main():
    liste = [
        CarteBancaire(50.00, '4111111111111111', '123'),
        CarteBancaire(12.50, '4012888888881881', '456'),
        PayPal(29.99, 'amina@example.com', 'token-demo-001'),
        PayPal(5.00, 'youssef@example.com', 'token-demo-002'),
        Crypto(100.00, 'wallet-btc-demo', 'BTC'),
        Crypto(75.00, 'wallet-eth-demo', 'ETH'),
    ]
    traiter_paiements(liste)


if __name__ == '__main__':
    main()
