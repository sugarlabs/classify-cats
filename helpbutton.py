#!/usr/bin/env python
# -*- coding: utf-8 -*-
# Copyright (C) 2012, Gonzalo Odiard <godiard@gmail.com>

# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation; either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program; if not, write to the Free Software
# Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA  02110-1301  USA

# HelpButton widget

from gettext import gettext as _

from gi.repository import Gtk
from gi.repository import Gdk
from gi.repository import GObject

from sugar3.graphics.toolbutton import ToolButton
from sugar3.graphics.icon import Icon
from sugar3.graphics import style


class HelpButton(Gtk.ToolItem):

    def __init__(self, **kwargs):
        GObject.GObject.__init__(self)

        help_button = ToolButton('toolbar-help')
        help_button.set_tooltip(_('Help'))
        self.add(help_button)

        self._palette = help_button.get_palette()

        sw = Gtk.ScrolledWindow()
        sw.set_size_request(int(Gdk.Screen.width() / 2.8),
                            Gdk.Screen.height() - style.GRID_CELL_SIZE * 3)
        sw.set_policy(Gtk.PolicyType.NEVER, Gtk.PolicyType.AUTOMATIC)

        self._vbox = Gtk.Box()
        self._vbox.set_orientation(Gtk.Orientation.VERTICAL)
        self._vbox.set_homogeneous(False)

        sw.add_with_viewport(self._vbox)

        self._palette.set_content(sw)
        sw.show_all()

        help_button.connect('clicked', self.__help_button_clicked_cb)

    def __help_button_clicked_cb(self, button):
        self._palette.popup(immediate=True)

    def add_section(self, section_text, icon=None):
        hbox = Gtk.Box()
        label = Gtk.Label()
        label.set_justify(Gtk.Justification.FILL)
        label.set_use_markup(True)
        label.set_markup('<b>%s</b>' % section_text)
        label.set_line_wrap(True)
        label.set_halign(Gtk.Align.START)
        hbox.pack_start(label, True, True, 4)
        if icon is not None:
            _icon = Icon(icon_name=icon)
            hbox.pack_end(_icon, False, False, 10)
        hbox.show_all()
        self._vbox.pack_start(hbox, True, True, padding=5)

    def add_paragraph(self, text, icon=None):
        hbox = Gtk.Box()
        label = Gtk.Label(label=text)
        label.set_justify(Gtk.Justification.FILL)
        label.set_line_wrap(True)
        label.set_halign(Gtk.Align.START)
        hbox.pack_start(label, True, True, 20)

        if icon is not None:
            _icon = Icon(icon_name=icon)
            hbox.pack_end(_icon, False, False, 20)

        hbox.show_all()
        self._vbox.pack_start(hbox, True, True, padding=3)


def create_help(toolbar):
    helpitem = HelpButton()
    toolbar.insert(helpitem, -1)
    helpitem.show()

    helpitem.add_section(_('1-Classify each kind of cat as even or odd'))
    helpitem.add_paragraph(
        _('Group and count cats by their colors.'))
    helpitem.add_paragraph(
         _('Drag all cats of a particular color'
           ' to either the even or odd category based on their parity.'))

    helpitem.add_section(_('2-Is the amount of cats on screen even or odd?'))
    helpitem.add_paragraph(
        _('observe the total count of cats present on screen.'))
    helpitem.add_paragraph(
        _('Click on either side of the screen to select '
          'the correct parity (even or odd).'))

    helpitem.add_section(_('3-Choose the cat which has an odd/even count'))
    helpitem.add_paragraph(
        _('The selected cat should have an odd/even'
          ' count based on its color.'))
    helpitem.add_paragraph(
        _('Choose the cat that matches the asked parity in the game.'))

    helpitem.add_paragraph(
        _('To start the game, click on the star icon. '
          'To stop the game, simply click the star icon again.'))
