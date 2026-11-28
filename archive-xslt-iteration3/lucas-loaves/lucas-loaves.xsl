<?xml version="1.0" encoding="UTF-8"?>
<!-- ==========================================================
     Luca's Loaves - XSLT stylesheet
     Transforms lucas-loaves.xml into an HTML5 page
     ========================================================== -->
<xsl:stylesheet version="1.0" xmlns:xsl="http://www.w3.org/1999/XSL/Transform">

    <xsl:output method="html" encoding="UTF-8" indent="yes" doctype-system="about:legacy-compat"/>

    <xsl:template match="/bakery">
        <html lang="{@lang}">
            <head>
                <meta charset="UTF-8"/>
                <meta name="viewport" content="width=device-width, initial-scale=1"/>
                <title><xsl:value-of select="business/name"/></title>
                <link rel="stylesheet" href="lucas-loaves.css"/>
            </head>
            <body>

                <!-- Header -->
                <header>
                    <h1><xsl:value-of select="business/name"/></h1>
                    <p class="slogan"><xsl:value-of select="business/slogan"/></p>
                </header>

                <main>
                    <!-- Multimedia: gif + sound -->
                    <section class="media">
                        <img src="{media/animation/@src}" alt="{media/animation/@alt}"/>
                        <p class="sound-label"><xsl:value-of select="media/sound/@label"/></p>
                        <audio controls="controls">
                            <source src="{media/sound/@src}" type="{media/sound/@type}"/>
                            Your browser does not support the audio element.
                        </audio>
                    </section>

                    <!-- Products -->
                    <section class="products">
                        <h2>Our Loaves</h2>
                        <xsl:for-each select="products/product">
                            <article class="card {@flour}" id="{@id}">
                                <h3><xsl:value-of select="name"/></h3>
                                <p class="price">$<xsl:value-of select="format-number(price, '0.00')"/></p>
                                <p class="description"><xsl:value-of select="description"/></p>
                            </article>
                        </xsl:for-each>
                    </section>
                </main>

                <footer>
                    <p><xsl:value-of select="footer"/></p>
                </footer>

            </body>
        </html>
    </xsl:template>

</xsl:stylesheet>
