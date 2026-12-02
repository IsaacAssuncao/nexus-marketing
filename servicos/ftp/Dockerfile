FROM alpine:3.20

RUN apk add --no-cache vsftpd shadow \
    && mkdir -p /var/empty /etc/vsftpd /home/marketing/campanhas \
    && adduser -D -h /home/marketing -s /bin/sh marketing \
    && echo "marketing:Nexus2026" | chpasswd \
    && chown root:root /home/marketing \
    && chmod 755 /home/marketing

COPY vsftpd.conf /etc/vsftpd/vsftpd.conf
COPY arquivos/ /home/marketing/campanhas/

RUN sed -i 's/\r$//' /etc/vsftpd/vsftpd.conf \
    && chown -R marketing:marketing /home/marketing/campanhas \
    && chmod 644 /home/marketing/campanhas/* \
    && chmod 755 /home/marketing /home/marketing/campanhas

EXPOSE 21 30000-30009

CMD ["vsftpd", "/etc/vsftpd/vsftpd.conf"]
