<?xml version="1.0" encoding="UTF-8"?>
<!-- ==========================================================
     Bryan's Cafe - XSLT stylesheet
     Transforms bryans-cafe.xml into an HTML5 page
     ========================================================== -->
<xsl:stylesheet version="1.0" xmlns:xsl="http://www.w3.org/1999/XSL/Transform">

    <xsl:output method="html" encoding="UTF-8" indent="yes" doctype-system="about:legacy-compat"/>

    <xsl:template match="/cafe">
        <html lang="{@lang}">
            <head>
                <meta charset="UTF-8"/>
                <meta name="viewport" content="width=device-width, initial-scale=1"/>
                <title><xsl:value-of select="business/name"/> - <xsl:value-of select="menu/title"/></title>
                <link rel="stylesheet" href="bryans-cafe.css"/>
            </head>
            <body>

                <!-- Header -->
                <header>
                    <h1><xsl:value-of select="business/name"/></h1>
                    <p class="slogan"><xsl:value-of select="business/slogan"/></p>
                    <p class="hours"><xsl:value-of select="business/hours"/></p>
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

                    <!-- Menu table -->
                    <section class="menu">
                        <h2><xsl:value-of select="menu/title"/></h2>
                        <table>
                            <thead>
                                <tr>
                                    <th scope="col">Dish</th>
                                    <th scope="col">Description</th>
                                    <th scope="col">Price</th>
                                </tr>
                            </thead>
                            <tbody>
                                <xsl:for-each select="menu/dish">
                                    <tr id="{@id}">
                                        <td class="dish-name">
                                            <xsl:value-of select="name"/>
                                            <!-- Show a badge only when the dietary attribute is present -->
                                            <xsl:if test="@dietary = 'vegetarian'">
                                                <span class="badge" title="Vegetarian">V</span>
                                            </xsl:if>
                                        </td>
                                        <td><xsl:value-of select="description"/></td>
                                        <td class="price">$<xsl:value-of select="format-number(price, '0.00')"/></td>
                                    </tr>
                                </xsl:for-each>
                            </tbody>
                        </table>
                        <p class="legend"><span class="badge">V</span> = suitable for vegetarians</p>
                    </section>
                </main>

                <footer>
                    <p><xsl:value-of select="footer"/></p>
                </footer>

            </body>
        </html>
    </xsl:template>

</xsl:stylesheet>
